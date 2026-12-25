"""Home Assistant entities through MQTT discovery: the number of connected
clients, whether the access point runs, and optionally a device tracker per client."""

import http.client
import json
import logging
import os
import re
import socket
import urllib.request

log = logging.getLogger(__name__)

PREFIX = "homeassistant"
BASE = "wifi-router"


class _UnixHTTPConnection(http.client.HTTPConnection):
    def __init__(self, path, timeout=10):
        super().__init__("supervisor", timeout=timeout)
        self.socket_path = path

    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.settimeout(self.timeout)
        self.sock.connect(self.socket_path)


def supervisor_get(path):
    """GET from the Supervisor API: over its socket, which identifies the app,
    or over TCP with the token on Supervisors without one. Returns the JSON."""
    socket_path = os.environ.get("SUPERVISOR_SOCKET")
    if socket_path and os.path.exists(socket_path):
        conn = _UnixHTTPConnection(socket_path)
        try:
            conn.request("GET", path)
            response = conn.getresponse()
            if response.status != 200:
                raise OSError(f"Supervisor API {path}: HTTP {response.status}")
            return json.load(response)
        finally:
            conn.close()
    token = os.environ.get("SUPERVISOR_TOKEN")
    if not token:
        raise OSError("no Supervisor API")
    request = urllib.request.Request(f"http://supervisor{path}",
                                     headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)


def supervisor_mqtt():
    """The MQTT broker Home Assistant uses (e.g. the Mosquitto broker app), or None."""
    try:
        data = supervisor_get("/services/mqtt").get("data") or {}
    except (OSError, ValueError) as err:
        log.debug(f"No MQTT service: {err}")
        return None
    return data if data.get("host") else None


def object_id(text):
    return re.sub(r"[^a-z0-9_]+", "_", text.lower()).strip("_")


class HAEntities:
    def __init__(self, cfg, version="dev"):
        self.cfg = cfg
        self.node = object_id(f"wifi_router_{cfg.interface}")
        self.status_topic = f"{BASE}/{cfg.interface}/status"
        self.state_topic = f"{BASE}/{cfg.interface}/state"
        self.device = {
            "identifiers": [self.node],
            "name": f"Wi-Fi {cfg.ssid}",
            "manufacturer": "Wi-Fi Router app",
            "model": f"Access point on {cfg.interface}",
            "sw_version": version,
        }
        self.client = None
        self._last = None
        # {mac: name} of the announced device trackers
        self.trackers = {}

    def connect(self, broker):
        from paho.mqtt import client as mqtt_client
        client = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2,
                                    client_id=f"wifi-router-{self.node}")
        if broker.get("username"):
            client.username_pw_set(broker["username"], broker.get("password"))
        client.will_set(self.status_topic, "offline", retain=True)

        def on_connect(client, userdata, flags, reason_code, properties):
            if reason_code.is_failure:
                log.warning(f"MQTT broker refused the connection: {reason_code}")
                return
            log.info("Connected to MQTT: publishing Home Assistant entities")
            client.subscribe(f"{PREFIX}/status")
            self._announce()
        client.on_connect = on_connect
        client.on_message = lambda c, u, msg: msg.payload == b"online" and self._announce()
        client.reconnect_delay_set(1, 60)
        client.connect_async(broker["host"], int(broker.get("port") or 1883))
        client.loop_start()
        self.client = client

    def _publish(self, topic, payload, retain=False):
        if self.client:
            self.client.publish(topic, payload if isinstance(payload, str) else json.dumps(payload),
                                retain=retain)

    def _common(self, domain, key, name):
        return {
            "name": name,
            "unique_id": f"{self.node}_{key}",
            "default_entity_id": f"{domain}.{self.node}_{key}",
            "device": self.device,
            "availability_topic": self.status_topic,
        }

    def _announce(self):
        self._publish(self.status_topic, "online", retain=True)
        self._publish(f"{PREFIX}/sensor/{self.node}/clients/config", {
            **self._common("sensor", "clients", "Connected clients"),
            "state_topic": self.state_topic,
            "value_template": "{{ value_json.online }}",
            "json_attributes_topic": self.state_topic,
            "json_attributes_template": "{{ {'clients': value_json.names} | tojson }}",
            "unit_of_measurement": "clients",
            "state_class": "measurement",
            "icon": "mdi:devices",
        }, retain=True)
        self._publish(f"{PREFIX}/binary_sensor/{self.node}/running/config", {
            **self._common("binary_sensor", "running", "Access point"),
            "state_topic": self.state_topic,
            "value_template": "{{ 'ON' if value_json.running else 'OFF' }}",
            "device_class": "running",
        }, retain=True)
        self.trackers = {}
        if self._last:
            self.publish(self._last)

    def _tracker(self, client):
        mac = client["mac"]
        key = "client_" + mac.replace(":", "")
        self._publish(f"{PREFIX}/device_tracker/{self.node}/{key}/config", {
            **self._common("device_tracker", key, client["name"] or mac),
            "state_topic": f"{BASE}/{self.cfg.interface}/client/{key}",
            "json_attributes_topic": f"{BASE}/{self.cfg.interface}/client/{key}/attributes",
            "payload_home": "home",
            "payload_not_home": "not_home",
            "source_type": "router",
            "icon": "mdi:wifi",
        }, retain=True)
        self.trackers[mac] = client["name"]
        return key

    def publish(self, state):
        """Publish the current state (Router.state())."""
        self._last = state
        clients = state["clients"]
        self._publish(self.state_topic, {
            "online": state["counts"]["online"],
            "names": sorted(c["name"] or c["mac"] for c in clients if c["online"]),
            "running": state["ap"]["running"],
        }, retain=True)
        if not self.cfg.device_trackers:
            return
        # Forgotten devices: an empty config removes their tracker
        for mac in set(self.trackers) - {c["mac"] for c in clients}:
            key = "client_" + mac.replace(":", "")
            self._publish(f"{PREFIX}/device_tracker/{self.node}/{key}/config", "", retain=True)
            del self.trackers[mac]
        for client in clients:
            mac = client["mac"]
            key = "client_" + mac.replace(":", "")
            if self.trackers.get(mac) != client["name"]:
                self._tracker(client)
            topic = f"{BASE}/{self.cfg.interface}/client/{key}"
            self._publish(topic, "home" if client["online"] else "not_home", retain=True)
            self._publish(f"{topic}/attributes", {
                "ip": client["ip"], "ipv6": client.get("ipv6", []), "mac": mac, "host_name": client["hostname"],
                "signal": client.get("signal"),
            }, retain=True)

    def close(self):
        if self.client:
            self._publish(self.status_topic, "offline", retain=True)
            self.client.disconnect()
            self.client.loop_stop()
