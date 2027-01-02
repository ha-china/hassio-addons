"""Translate Telegraf JSON metrics into Home Assistant MQTT discovery sensors."""

import hashlib
import json
import logging
import os
import re
import time

HA_PREFIX = "homeassistant/sensor"
STATE_PREFIX = "telegraf2ha"
# "online"/"offline" while the add-on is (not) connected
AVAILABILITY_TOPIC = f"{STATE_PREFIX}/status"

# Tags whose values are appended to the metric name, so that e.g. two disks
# become two sensors: device/interface (disk, net), feature/chip (sensors),
# cpu (cpu with percpu), name (diskio), sensor (temp), container_name (docker).
# Up to 0.1.4 only the first three were used: keep them first, so that sensors
# without the other tags keep their names.
ID_TAGS = ("device", "interface", "feature", "cpu", "chip", "sensor", "name", "container_name")

log = logging.getLogger(__name__)


def cleanout_string(string):
    """Make a name safe for IDs. Replaces '-' and '/' (as before) and any other
    character that is not a letter, digit or '_'."""
    return re.sub(r"[^a-zA-Z0-9_]", "_", string)


def sensor_class(plugin, field):
    """Unit, device class and state class of a numeric field.

    Every numeric field gets a state class, so that Home Assistant keeps
    long-term statistics. Well known Telegraf fields also get a unit."""
    for suffix in ("_dt", "_rate"):
        # Rate of a counter: calculated by calc_rate (_dt) or by Telegraf's
        # derivative aggregator (_rate)
        if field.endswith(suffix):
            if sensor_class(plugin, field[:-len(suffix)]).get("device_class") == "data_size":
                return {"unit_of_measurement": "B/s", "device_class": "data_rate",
                        "state_class": "measurement"}
            return {"state_class": "measurement"}
    if field.endswith("_percent") or (plugin == "cpu" and field.startswith("usage_")):
        return {"unit_of_measurement": "%", "state_class": "measurement"}
    if plugin == "system" and field == "uptime":
        return {"unit_of_measurement": "s", "device_class": "duration", "state_class": "measurement"}
    if (plugin == "sensors" and field.startswith("temp_") and not field.endswith("_alarm")) \
            or (plugin == "temp" and field == "temp"):
        return {"unit_of_measurement": "°C", "device_class": "temperature", "state_class": "measurement"}
    if (plugin == "net" and field in ("bytes_recv", "bytes_sent")) \
            or (plugin == "diskio" and field in ("read_bytes", "write_bytes")):
        # Counters since boot
        return {"unit_of_measurement": "B", "device_class": "data_size", "state_class": "total_increasing"}
    if field.endswith("_bytes"):
        # e.g. fields renamed with Telegraf's multifile input
        return {"unit_of_measurement": "B", "device_class": "data_size", "state_class": "measurement"}
    if plugin in ("mem", "disk", "swap") and field in ("total", "used", "free", "available"):
        return {"unit_of_measurement": "B", "device_class": "data_size", "state_class": "measurement"}
    return {"state_class": "measurement"}


def topic_safe(string):
    """Make a name safe as a level of a discovery topic, which HA only accepts
    as [a-zA-Z0-9_-]. Keeps '-', so topics that were valid stay the same."""
    return re.sub(r"[^a-zA-Z0-9_-]", "_", string)


class RateCalculator:
    """Rate of change of one counter field between consecutive metrics."""

    def __init__(self):
        self._prev = None  # (value, timestamp) of the previous sample
        self._rate = 0.0   # last computed rate, 0.0 until there are two samples

    def rate(self, value, t):
        if self._prev is not None:
            prev_value, prev_t = self._prev
            if t <= prev_t:
                # Duplicate or out-of-order metric: keep the previous sample
                return self._rate
            if value >= prev_value:
                self._rate = (value - prev_value) / (t - prev_t)
            # else: the counter was reset (e.g. after a reboot). Keep the last
            # rate rather than reporting a huge negative one, and count from here.
        self._prev = (value, t)
        return self._rate


class telegraf_mqtt_bridge:
    def __init__(self, transmit_callback, calc_rate="", sw_version="dev", expire_after=0):
        self.transmit = transmit_callback
        self.sw_version = sw_version
        # Seconds after which HA shows a sensor as unavailable when no new
        # value arrives, e.g. because its host is down. 0 disables it.
        self.expire_after = expire_after
        # calc_rate is a comma separated list of measurement UIDs
        self.rates = {uid.strip(): RateCalculator() for uid in calc_rate.split(",") if uid.strip()}
        # unique_id -> (discovery topic, discovery payload)
        self.announced = {}

    def handle(self, topic, payload):
        """Process one MQTT message from Telegraf. Bad messages are logged and skipped."""
        try:
            data = json.loads(payload)
        except ValueError as err:
            log.warning(f"Ignoring non-JSON message on {topic}: {err}")
            return

        # With batching enabled, Telegraf's JSON serializer wraps the metrics
        # in {"metrics": [...]}
        if isinstance(data, dict) and isinstance(data.get("metrics"), list):
            metrics = data["metrics"]
        else:
            metrics = [data]

        for metric in metrics:
            try:
                self._handle_metric(topic, metric)
            except Exception:
                log.exception(f"Failed to process metric on {topic}: {str(metric)[:300]}")

    def announce_all(self):
        """Publish again every discovery config, e.g. after Home Assistant restarted."""
        for topic, config in self.announced.values():
            self.transmit(topic, json.dumps(config), retain=True)

    def forget(self, topic):
        """Forget an announced config (removed by the cleaner), so that it is not
        announced again unless its field reports again."""
        self.announced = {uid: (t, c) for uid, (t, c) in self.announced.items() if t != topic}

    def _handle_metric(self, topic, metric):
        if not (isinstance(metric, dict)
                and isinstance(metric.get("name"), str)
                and isinstance(metric.get("fields"), dict) and metric["fields"]
                and isinstance(metric.get("tags", {}), dict)):
            log.warning(f"Ignoring message on {topic} that is not a Telegraf JSON metric: {str(metric)[:300]}")
            return

        metric.setdefault("tags", {})
        # Telegraf omits the host tag with omit_hostname = true. Its default
        # MQTT topic is <prefix>/<host>/<plugin>, so fall back to that.
        host = metric["tags"].get("host")
        if not host:
            levels = topic.split("/")
            host = (levels[-2] if len(levels) >= 3 else "") or "telegraf"

        base_name, sensor = self._sensor_name(metric)
        fields = self._add_rates(host, sensor, metric["fields"], metric.get("timestamp") or time.time())

        new = [self._announce(host, sensor, base_name, metric["name"], field, value)
               for field, value in fields.items()]

        self.transmit(self._state_topic(host, sensor), json.dumps(fields))

        if any(new):
            log.info(f"Added sensor: {STATE_PREFIX}/{host}/{sensor}/[{','.join(fields)}]")

    @staticmethod
    def _sensor_name(metric):
        """Return (name without uid suffix, full sensor name)."""
        tags = metric["tags"]
        name = metric["name"]

        # Use tag values to differentiate measurements with same name
        for tag in ID_TAGS:
            name += ("_" + tags.get(tag, "")).rstrip("_")

        # Append a suffix derived from the field names, to differ metrics with the
        # same name but different fields (e.g. the several "system" metrics).
        # Note: hashes the str() of dict_keys; keep it so existing names stay stable.
        uid = hashlib.sha1(str(metric["fields"].keys()).encode()).hexdigest()[0:2]

        base_name = cleanout_string(name)
        return base_name, f"{base_name}_{uid}"

    def _add_rates(self, host, sensor, fields, t):
        """Return the fields, plus a <field>_dt rate for the ones listed in calc_rate."""
        if not self.rates:
            return fields

        fields = dict(fields)
        for field, value in list(fields.items()):
            calc = self.rates.get(cleanout_string(f"{host}_{sensor}_{field}"))
            if calc is None:
                continue
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                log.warning(f"Cannot calculate the rate of non-numeric field {host}_{sensor}_{field}")
                continue
            fields[f"{field}_dt"] = calc.rate(value, t)
        return fields

    @staticmethod
    def _state_topic(host, sensor):
        return f"{STATE_PREFIX}/{topic_safe(host)}/{sensor}/data"

    def _announce(self, host, sensor, base_name, plugin, field, value):
        """Publish the discovery config of a field the first time it is seen."""
        unique_id = f"{host}_{sensor}_{field}"
        if unique_id in self.announced:
            return False

        config = {
            # HA prefixes the device (host) name itself
            "name": f"{base_name}_{field}",
            "state_topic": self._state_topic(host, sensor),
            "device": {
                # One device per Telegraf host
                "identifiers": [f"telegraf2ha_{cleanout_string(host)}"],
                "model": "Telegraf host",
                "name": host,
                "sw_version": self.sw_version,
                "manufacturer": "telegraf2ha",
            },
            "unique_id": unique_id,
            "platform": "mqtt",
            "availability_topic": AVAILABILITY_TOPIC,
        }
        if self.expire_after:
            config["expire_after"] = self.expire_after

        # value_json["x"] rather than value_json.x: field names may contain
        # characters such as '-' or '.'
        ref = f"value_json[{json.dumps(field)}]"

        # Telegraf fields can be numbers, booleans or strings (e.g. inputs.system "os").
        # Only numeric fields can be rounded and carry a unit of measurement.
        if isinstance(value, bool):
            config["value_template"] = f"{{{{ {ref} | round(2) }}}}"
        elif isinstance(value, (int, float)):
            config.update(sensor_class(plugin, field))
            config["value_template"] = f"{{{{ {ref} | round(2) }}}}"
        else:
            # Text sensor: no unit, otherwise HA expects a numeric state
            config["value_template"] = f"{{{{ {ref} }}}}"

        topic = f"{HA_PREFIX}/{topic_safe(host)}/{sensor}_{topic_safe(field)}/config"
        self.announced[unique_id] = (topic, config)
        log.info(f"Added measurement UID: {cleanout_string(unique_id)}")
        self.transmit(topic, json.dumps(config), retain=True)
        return True


def _duration(seconds):
    if seconds < 120:
        return f"{seconds:.0f} s"
    if seconds < 2 * 3600:
        return f"{seconds / 60:.0f} min"
    return f"{seconds / 3600:.1f} h"


class StaleSensorCleaner:
    """Removes the sensors of this add-on that stopped reporting.

    Home Assistant keeps an MQTT sensor for as long as its retained discovery
    config is on the broker, so sensors of removed Telegraf inputs or hosts stay
    forever. This learns the add-on's configs from the broker, tracks when each
    sensor (state topic) last got data, and clears the configs of sensors silent
    for longer than max_age seconds. Home Assistant then deletes the entities,
    and the device once it has none left.
    """

    def __init__(self, transmit, max_age, state_file=None, clock=time.time):
        self.transmit = transmit
        self.max_age = max_age
        self.state_file = state_file
        self.clock = clock
        # The fields of a measurement share its state topic, and each sensor
        # picks its own with value_template: a field that stops coming (e.g.
        # an option turned off) leaves the topic going. So data is tracked per
        # field, under "<state topic>#<field>".
        self.configs = {}    # discovery topic -> key, of this add-on's sensors
        self.last_seen = {}  # key -> time of the last data
        self._load()

    def config_seen(self, topic, payload):
        """A discovery config was published on the broker (retained ones arrive
        when subscribing)."""
        if not payload:
            self.configs.pop(topic, None)
            return
        try:
            config = json.loads(payload)
            state_topic = config.get("state_topic")
        except (ValueError, AttributeError):
            return
        if not isinstance(state_topic, str) or not state_topic.startswith(f"{STATE_PREFIX}/"):
            return  # another integration's sensor
        key = self._key(state_topic, self._field(config.get("value_template")))
        self.configs[topic] = key
        # Sensors not seen before (e.g. when cleanup was just enabled) get the
        # whole max_age from now, before they are removed.
        self.last_seen.setdefault(key, self.clock())

    @staticmethod
    def _field(template):
        """The field a value_template reads: value_json["<field>"], as
        telegraf_mqtt_bridge writes it. None for another template."""
        match = re.search(r'value_json\[("(?:[^"\\]|\\.)*")\]', template or "")
        try:
            return json.loads(match.group(1)) if match else None
        except ValueError:
            return None

    @staticmethod
    def _key(state_topic, field):
        return f"{state_topic}#{field}" if field is not None else state_topic

    def data_seen(self, state_topic, fields=()):
        """Data arrived on state_topic, with these fields."""
        now = self.clock()
        self.last_seen[state_topic] = now
        for field in fields:
            self.last_seen[self._key(state_topic, field)] = now

    def sweep(self):
        """Clear the configs of sensors without data for max_age. Returns their topics."""
        if not self.configs:
            # Nothing received from the broker yet: keep the saved times
            return []
        now = self.clock()
        stale = [topic for topic, key in self.configs.items()
                 if now - self.last_seen.get(key, now) > self.max_age]
        for topic in stale:
            log.info(f"Removing sensor without data for {_duration(now - self.last_seen[self.configs[topic]])}: {topic}")
            self.transmit(topic, "", retain=True)
            del self.configs[topic]
        # Keep times only of sensors that still exist
        live = set(self.configs.values())
        self.last_seen = {st: t for st, t in self.last_seen.items() if st in live}
        self.save()
        return stale

    def _load(self):
        if not self.state_file or not os.path.exists(self.state_file):
            return
        try:
            with open(self.state_file) as f:
                self.last_seen = {k: float(v) for k, v in json.load(f)["last_seen"].items()}
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
            log.warning(f"Ignoring unreadable {self.state_file}: {err}")

    def save(self):
        if not self.state_file:
            return
        tmp = f"{self.state_file}.tmp"
        try:
            with open(tmp, "w") as f:
                json.dump({"last_seen": self.last_seen}, f)
            os.replace(tmp, self.state_file)
        except OSError as err:
            log.warning(f"Cannot save {self.state_file}: {err}")
