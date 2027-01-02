"""Tests of the Telegraf to Home Assistant translation.

Run from the add-on folder with: python3 -m unittest discover tests
"""

import json
import logging
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source"))

from bridge import RateCalculator, StaleSensorCleaner, sensor_class, telegraf_mqtt_bridge  # noqa: E402

logging.disable(logging.CRITICAL)


def metric(name, fields, host="srv", timestamp=100, **tags):
    tags = {"host": host, **tags} if host else tags
    return {"name": name, "tags": tags, "timestamp": timestamp, "fields": fields}


class BridgeTest(unittest.TestCase):
    def setUp(self):
        self.published = []
        self.bridge = self.make_bridge()

    def make_bridge(self, **kwargs):
        return telegraf_mqtt_bridge(lambda topic, payload, retain=False:
                               self.published.append((topic, payload, retain)), **kwargs)

    def send(self, payload, topic="telegraf/srv/plugin"):
        if not isinstance(payload, (bytes, str)):
            payload = json.dumps(payload)
        self.bridge.handle(topic, payload)

    def configs(self):
        """Published discovery configs, by unique_id."""
        return {json.loads(p)["unique_id"]: (t, json.loads(p))
                for t, p, _ in self.published if t.endswith("/config")}

    def config(self, field):
        """The discovery config of the (only) sensor of this field."""
        [config] = [c for uid, (_, c) in self.configs().items() if uid.endswith(f"_{field}")]
        return config

    def data(self):
        return [(t, json.loads(p)) for t, p, _ in self.published if t.endswith("/data")]


class TestDiscovery(BridgeTest):
    def test_ids_and_topics_stay_compatible(self):
        # Names, IDs and topics of sensors that existed before 0.2.0 must not
        # change, or users get duplicate entities. Expected values are what
        # 0.1.4 published for the same metrics.
        self.send(metric("disk", {"free": 1, "used": 2}, device="sda1", fstype="ext4", path="/"))
        self.send(metric("net", {"bytes_recv": 1}, interface="eth0"))
        self.send(metric("system", {"load1": 0.5}))
        self.assertEqual(set(self.configs()), {
            "srv_disk_sda1_0f_free", "srv_disk_sda1_0f_used",
            "srv_net_eth0_5a_bytes_recv",
            "srv_system_a1_load1",
        })
        topic, config = self.configs()["srv_disk_sda1_0f_free"]
        self.assertEqual(topic, "homeassistant/sensor/srv/disk_sda1_0f_free/config")
        self.assertEqual(config["state_topic"], "telegraf2ha/srv/disk_sda1_0f/data")

    def test_text_fields(self):
        # https://github.com/joaofl/hassio-addons/issues/43
        self.send(metric("system", {"os": "linux", "uptime": 5}))
        os_config = self.config("os")
        self.assertEqual(os_config["value_template"], '{{ value_json["os"] }}')
        self.assertNotIn("unit_of_measurement", os_config)
        self.assertNotIn("state_class", os_config)
        uptime_config = self.config("uptime")
        self.assertEqual(uptime_config["value_template"], '{{ value_json["uptime"] | round(2) }}')

    def test_one_device_per_host(self):
        # https://github.com/joaofl/hassio-addons/issues/37
        self.send(metric("system", {"load1": 0.5}, host="pi"))
        self.send(metric("system", {"load1": 0.5}, host="nas"))
        devices = {c["device"]["name"]: c["device"]["identifiers"] for _, c in self.configs().values()}
        self.assertEqual(devices, {"pi": ["telegraf2ha_pi"], "nas": ["telegraf2ha_nas"]})

    def test_entity_name_leaves_out_host(self):
        # HA prefixes the device name itself
        self.send(metric("system", {"load1": 0.5}))
        self.assertEqual(self.configs()["srv_system_a1_load1"][1]["name"], "system_load1")

    def test_topics_only_use_valid_characters(self):
        self.send(metric("x", {"bytes-recv": 1, "temp.input": 2}, host="nas.lan"))
        topics = sorted(t for t, _ in self.configs().values())
        self.assertEqual(len(topics), 2)
        self.assertRegex(topics[0], r"^homeassistant/sensor/nas_lan/x_[0-9a-f]{2}_bytes-recv/config$")
        self.assertRegex(topics[1], r"^homeassistant/sensor/nas_lan/x_[0-9a-f]{2}_temp_input/config$")
        self.assertRegex(self.data()[0][0], r"^telegraf2ha/nas_lan/x_[0-9a-f]{2}/data$")

    def test_template_quotes_field_names(self):
        self.send(metric("x", {"bytes-recv": 1}))
        config = next(iter(self.configs().values()))[1]
        self.assertEqual(config["value_template"], '{{ value_json["bytes-recv"] | round(2) }}')

    def test_tags_tell_metrics_apart(self):
        for cpu in ("cpu0", "cpu1", "cpu-total"):
            self.send(metric("cpu", {"usage_idle": 1.0}, cpu=cpu))
        for chip in ("coretemp-isa-0000", "nvme-pci-0100"):
            self.send(metric("sensors", {"temp_input": 40.0}, chip=chip, feature="temp1"))
        self.assertEqual(len({t for t, _ in self.data()}), 5)

    def test_sensor_classes(self):
        self.send(metric("net", {"bytes_recv": 1}, interface="eth0"))
        self.send(metric("cpu", {"usage_idle": 1.0}, cpu="cpu-total"))
        self.send(metric("x", {"flag": True}))
        configs = [c for _, c in self.configs().values()]
        net, cpu, flag = configs
        self.assertEqual((net["unit_of_measurement"], net["device_class"], net["state_class"]),
                         ("B", "data_size", "total_increasing"))
        self.assertEqual((cpu["unit_of_measurement"], cpu["state_class"]), ("%", "measurement"))
        self.assertNotIn("state_class", flag)
        self.assertEqual(sensor_class("system", "load1"), {"state_class": "measurement"})
        self.assertEqual(sensor_class("net", "bytes_sent_dt")["unit_of_measurement"], "B/s")

    def test_rate_fields(self):
        # calc_rate (_dt) and Telegraf's derivative aggregator (_rate)
        for field in ("bytes_recv_dt", "bytes_recv_rate"):
            self.assertEqual(sensor_class("net", field), {
                "unit_of_measurement": "B/s", "device_class": "data_rate",
                "state_class": "measurement"})
        self.assertEqual(sensor_class("diskio", "write_bytes_rate")["device_class"], "data_rate")
        self.assertEqual(sensor_class("diskio", "write_bytes")["state_class"], "total_increasing")
        self.assertEqual(sensor_class("system", "load1_rate"), {"state_class": "measurement"})

    def test_availability_and_expire_after(self):
        self.send(metric("system", {"load1": 0.5}))
        config = next(iter(self.configs().values()))[1]
        self.assertEqual(config["availability_topic"], "telegraf2ha/status")
        self.assertNotIn("expire_after", config)

        self.published.clear()
        self.bridge = self.make_bridge(expire_after=60)
        self.send(metric("system", {"load1": 0.5}))
        self.assertEqual(next(iter(self.configs().values()))[1]["expire_after"], 60)

    def test_configs_are_retained_and_announced_once(self):
        self.send(metric("system", {"load1": 0.5}))
        self.send(metric("system", {"load1": 0.6}))
        configs = [p for t, p, r in self.published if t.endswith("/config")]
        self.assertEqual(len(configs), 1)
        self.assertTrue(all(r for t, _, r in self.published if t.endswith("/config")))
        self.assertEqual([d for _, d in self.data()], [{"load1": 0.5}, {"load1": 0.6}])

    def test_announce_all(self):
        self.send(metric("system", {"load1": 0.5, "load5": 0.4}))
        self.published.clear()
        self.bridge.announce_all()
        self.assertEqual(len(self.configs()), 2)


class TestBadInput(BridgeTest):
    def test_bad_messages_are_skipped(self):
        # https://github.com/joaofl/hassio-addons/issues/25
        for payload in (b"not json", b"[1, 2]", b'{"foo": 1}', b'{"name": "x", "fields": {}}',
                        b'{"name": "x", "fields": "nope"}', b"\xff"):
            self.send(payload)
        self.assertEqual(self.published, [])
        self.send(metric("system", {"load1": 0.5}))
        self.assertEqual(len(self.data()), 1)

    def test_batch_format(self):
        self.send({"metrics": [metric("system", {"load1": 0.5}), {"bad": 1},
                               metric("mem", {"used": 1})]})
        self.assertEqual(len(self.data()), 2)

    def test_error_in_one_metric_does_not_stop_the_batch(self):
        # Passes validation, then fails (tags are strings in Telegraf)
        broken = metric("system", {"load1": 0.5}, host=12)
        self.send({"metrics": [broken, metric("mem", {"used": 1})]})
        self.assertEqual(len(self.data()), 1)

    def test_host_from_topic_when_tag_missing(self):
        self.send(metric("mem", {"used": 1}, host=None), topic="telegraf/pi/mem")
        self.assertEqual(self.data()[0][0], "telegraf2ha/pi/mem_69/data")
        self.send(metric("mem", {"used": 1}, host=None), topic="telegraf//mem")
        self.assertEqual(self.data()[-1][0], "telegraf2ha/telegraf/mem_69/data")

    def test_missing_timestamp(self):
        self.bridge = self.make_bridge(calc_rate="srv_mem_69_used")
        m = metric("mem", {"used": 1})
        del m["timestamp"]
        self.send(m)
        self.assertEqual(self.data()[0][1], {"used": 1, "used_dt": 0.0})


class TestRates(BridgeTest):
    def test_calc_rate_adds_dt_field(self):
        self.bridge = self.make_bridge(calc_rate="srv_net_eth0_5a_bytes_recv")
        self.send(metric("net", {"bytes_recv": 1000}, interface="eth0", timestamp=100))
        self.send(metric("net", {"bytes_recv": 3000}, interface="eth0", timestamp=110))
        self.assertEqual([d["bytes_recv_dt"] for _, d in self.data()], [0.0, 200.0])
        self.assertIn("srv_net_eth0_5a_bytes_recv_dt", self.configs())

    def test_calc_rate_ignores_spaces(self):
        self.bridge = self.make_bridge(calc_rate=" srv_net_eth0_5a_bytes_recv , ")
        self.send(metric("net", {"bytes_recv": 1000}, interface="eth0", timestamp=100))
        self.assertIn("srv_net_eth0_5a_bytes_recv_dt", self.configs())

    def test_non_numeric_field_is_skipped(self):
        self.bridge = self.make_bridge(calc_rate="srv_system_e0_os")
        self.send(metric("system", {"os": "linux"}))
        self.assertEqual(self.data()[0][1], {"os": "linux"})

    def test_rate_calculator(self):
        r = RateCalculator()
        self.assertEqual(r.rate(0, 100), 0.0)      # first sample
        self.assertEqual(r.rate(1000, 110), 100.0)  # counter starting at 0
        self.assertEqual(r.rate(1000, 110), 100.0)  # same timestamp: no division by zero
        self.assertEqual(r.rate(900, 105), 100.0)   # out of order: ignored
        self.assertEqual(r.rate(3000, 120), 200.0)
        self.assertEqual(r.rate(50, 130), 200.0)    # counter reset: no negative rate
        self.assertEqual(r.rate(1050, 140), 100.0)  # counts from the reset value



class TestCleaner(unittest.TestCase):
    def setUp(self):
        self.now = 1000.0
        self.cleared = []
        self.cleaner = self.make_cleaner()

    def make_cleaner(self, state_file=None):
        return StaleSensorCleaner(lambda topic, payload, retain: self.cleared.append((topic, payload, retain)),
                                  max_age=3600, state_file=state_file, clock=lambda: self.now)

    def config(self, topic, state_topic):
        self.cleaner.config_seen(topic, json.dumps({"state_topic": state_topic}).encode())

    def test_removes_sensors_without_data(self):
        self.config("homeassistant/sensor/srv/cpu_44_usage_idle/config", "telegraf2ha/srv/cpu_44/data")
        self.config("homeassistant/sensor/srv/mem_69_used/config", "telegraf2ha/srv/mem_69/data")
        self.now += 3000
        self.cleaner.data_seen("telegraf2ha/srv/mem_69/data")
        self.assertEqual(self.cleaner.sweep(), [])
        self.now += 1000  # cpu silent for 4000 s, mem for 1000 s
        self.assertEqual(self.cleaner.sweep(), ["homeassistant/sensor/srv/cpu_44_usage_idle/config"])
        self.assertEqual(self.cleared, [("homeassistant/sensor/srv/cpu_44_usage_idle/config", "", True)])
        self.assertEqual(self.cleaner.sweep(), [])  # only once

    def test_field_that_stops_on_a_busy_topic(self):
        # calc_rate turned off: bytes_recv_dt stops, bytes_recv goes on, same topic
        for field in ("bytes_recv", "bytes_recv_dt", "we.ird\"name"):
            self.cleaner.config_seen(f"homeassistant/sensor/srv/net_{field}/config", json.dumps({
                "state_topic": "telegraf2ha/srv/net_51/data",
                "value_template": f"{{{{ value_json[{json.dumps(field)}] | round(2) }}}}"}))
        self.now += 3000
        self.cleaner.data_seen("telegraf2ha/srv/net_51/data", ["bytes_recv", "we.ird\"name"])
        self.now += 1000
        self.assertEqual(self.cleaner.sweep(), ["homeassistant/sensor/srv/net_bytes_recv_dt/config"])

    def test_keeps_saved_times_until_configs_arrive(self):
        self.cleaner.last_seen = {"telegraf2ha/srv/cpu_44/data": 900.0}
        self.assertEqual(self.cleaner.sweep(), [])
        self.assertEqual(self.cleaner.last_seen, {"telegraf2ha/srv/cpu_44/data": 900.0})

    def test_ignores_other_integrations(self):
        self.config("homeassistant/sensor/z2m/temp/config", "zigbee2mqtt/kitchen")
        self.cleaner.config_seen("homeassistant/sensor/x/y/config", b"not json")
        self.now += 10 ** 6
        self.assertEqual(self.cleaner.sweep(), [])

    def test_cleared_config_is_forgotten(self):
        self.config("homeassistant/sensor/srv/a/config", "telegraf2ha/srv/a/data")
        self.cleaner.config_seen("homeassistant/sensor/srv/a/config", b"")
        self.now += 10 ** 6
        self.assertEqual(self.cleaner.sweep(), [])

    def test_last_seen_survives_restart(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            state_file = os.path.join(tmp, "state.json")
            self.cleaner = self.make_cleaner(state_file)
            self.config("homeassistant/sensor/srv/a/config", "telegraf2ha/srv/a/data")
            self.cleaner.sweep()  # saves
            self.now += 4000
            restarted = self.make_cleaner(state_file)
            restarted.config_seen("homeassistant/sensor/srv/a/config",
                                  json.dumps({"state_topic": "telegraf2ha/srv/a/data"}))
            self.assertEqual(restarted.sweep(), ["homeassistant/sensor/srv/a/config"])

    def test_bridge_forgets_removed_sensor(self):
        published = []
        bridge = telegraf_mqtt_bridge(lambda t, p, retain=False: published.append(t))
        bridge.handle("telegraf/srv/mem", json.dumps(metric("mem", {"used": 1})))
        [topic] = [t for t in published if t.endswith("/config")]
        bridge.forget(topic)
        published.clear()
        bridge.announce_all()
        self.assertEqual(published, [])


if __name__ == "__main__":
    unittest.main()
