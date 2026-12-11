"""hostapd: its config file, and a client for its control socket."""

import logging
import os
import socket
import threading

log = logging.getLogger(__name__)


def hostapd_conf(cfg, ctrl_dir, deny_file, bridge=None):
    """The hostapd config for cfg (a config.Config)."""
    lines = [
        f"interface={cfg.interface}",
        "driver=nl80211",
        f"ctrl_interface={ctrl_dir}",
        f"ssid={cfg.ssid}",
        "utf8_ssid=1",
        f"ignore_broadcast_ssid={1 if cfg.hide_ssid else 0}",
        f"hw_mode={'a' if cfg.band == '5' else 'g'}",
        f"channel={cfg.channel}",
        "ieee80211n=1",
        # Needed for 802.11n speeds, and by many clients
        "wmm_enabled=1",
        f"ap_isolate={1 if cfg.client_isolation else 0}",
        # WPA2-Personal, AES
        "auth_algs=1",
        "wpa=2",
        "wpa_key_mgmt=WPA-PSK",
        "rsn_pairwise=CCMP",
        # Blocked clients
        "macaddr_acl=0",
        f"deny_mac_file={deny_file}",
        # Log to stdout: connections and authentications, not debug
        "logger_stdout=-1",
        "logger_stdout_level=2",
        "logger_syslog=0",
    ]
    if cfg.band == "5":
        lines.append("ieee80211ac=1")
    if len(cfg.passphrase) == 64:
        lines.append(f"wpa_psk={cfg.passphrase}")
    else:
        lines.append(f"wpa_passphrase={cfg.passphrase}")
    if cfg.country:
        lines += [f"country_code={cfg.country}", "ieee80211d=1"]
        if cfg.band == "5":
            lines.append("ieee80211h=1")
    if bridge:
        lines.append(f"bridge={bridge}")
    # Later lines win in hostapd: the user's options override ours
    lines += cfg.hostapd_options
    return "\n".join(lines) + "\n"


def parse_sta(text):
    """Parse a STA-FIRST/STA-NEXT/STA reply: (mac, {key: value}), or (None, {})."""
    lines = text.strip().splitlines()
    if not lines or lines[0] in ("FAIL", "UNKNOWN COMMAND") or "=" in lines[0]:
        return None, {}
    info = {}
    for line in lines[1:]:
        key, sep, value = line.partition("=")
        if sep:
            info[key] = value
    return lines[0].lower(), info


def station(info):
    """The useful fields of a station, as numbers."""
    def num(key):
        try:
            return int(info[key].split()[0])
        except (KeyError, ValueError, IndexError):
            return None
    return {
        # dBm, so always negative: some drivers (e.g. brcmfmac on Raspberry
        # Pis) don't measure it in AP mode and report 0
        "signal": signal if (signal := num("signal")) and signal < 0 else None,
        "connected_time": num("connected_time"),
        "inactive_msec": num("inactive_msec"),
        # From the AP's point of view: rx is what the client sent
        "rx_bytes": num("rx_bytes"),
        "tx_bytes": num("tx_bytes"),
        "authorized": "[AUTHORIZED]" in info.get("flags", ""),
    }


class HostapdControl:
    """Requests to hostapd's control socket (/run/hostapd/<interface>)."""

    _counter = 0

    def __init__(self, socket_path, timeout=3.0):
        self.socket_path = socket_path
        self.timeout = timeout
        self._lock = threading.Lock()

    def _open(self):
        HostapdControl._counter += 1
        local = f"/tmp/wifi-router-ctrl-{os.getpid()}-{HostapdControl._counter}"
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
        if os.path.exists(local):
            os.unlink(local)
        sock.bind(local)
        sock.settimeout(self.timeout)
        sock.connect(self.socket_path)
        return sock, local

    def request(self, command):
        with self._lock:
            sock, local = self._open()
            try:
                sock.send(command.encode())
                return sock.recv(16384).decode(errors="replace")
            finally:
                sock.close()
                os.unlink(local)

    def ping(self):
        try:
            return self.request("PING").strip() == "PONG"
        except OSError:
            return False

    def stations(self):
        """{mac: station dict} of the associated clients."""
        result = {}
        mac, info = parse_sta(self.request("STA-FIRST"))
        while mac and mac not in result:
            result[mac] = station(info)
            mac, info = parse_sta(self.request(f"STA-NEXT {mac}"))
        return result

    def deauthenticate(self, mac):
        return self.request(f"DEAUTHENTICATE {mac}").strip() == "OK"

    def deny(self, mac):
        """Block mac now (the deny file keeps it blocked after a restart)."""
        ok = self.request(f"DENY_ACL ADD_MAC {mac}").strip() == "OK"
        self.deauthenticate(mac)
        return ok

    def allow(self, mac):
        return self.request(f"DENY_ACL DEL_MAC {mac}").strip() == "OK"

    def listen(self, callback, stop):
        """Call callback(event) for each event, e.g. 'AP-STA-CONNECTED aa:..', until stop is set.
        Reconnects when hostapd restarts."""
        while not stop.is_set():
            try:
                sock, local = self._open()
            except OSError:
                stop.wait(2)
                continue
            try:
                sock.settimeout(5)
                sock.send(b"ATTACH")
                sock.recv(64)
                while not stop.is_set():
                    try:
                        message = sock.recv(4096).decode(errors="replace")
                    except socket.timeout:
                        # Make sure hostapd is still there
                        sock.send(b"PING")
                        continue
                    if message.startswith("<"):
                        callback(message.split(">", 1)[-1].strip())
            except OSError:
                stop.wait(2)
            finally:
                sock.close()
                if os.path.exists(local):
                    os.unlink(local)
