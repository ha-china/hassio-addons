"""The clients: what the user set for each (kept in /data), merged with what
hostapd (connected stations) and dnsmasq (leases) report."""

import ipaddress
import json
import logging
import os
import re
import time

log = logging.getLogger(__name__)

MAC = re.compile(r"^[0-9a-f]{2}(:[0-9a-f]{2}){5}$")
INTERNET = ("default", "allow", "deny")
# Fields a user can set, and their defaults
SETTINGS = {"name": "", "reserved_ip": "", "blocked": False, "internet": "default"}


def normalize_mac(mac):
    mac = str(mac).strip().lower().replace("-", ":")
    if not MAC.match(mac):
        raise ValueError(f"'{mac}' is not a MAC address")
    return mac


class ClientStore:
    def __init__(self, path=None, clock=time.time):
        self.path = path
        self.clock = clock
        # {mac: {name, reserved_ip, blocked, internet, hostname, first_seen, last_seen}}
        self.clients = {}
        self._load()

    def _load(self):
        if not self.path or not os.path.exists(self.path):
            return
        try:
            with open(self.path) as f:
                data = json.load(f)
            self.clients = {normalize_mac(mac): c for mac, c in data.get("clients", {}).items()}
        except (OSError, ValueError, AttributeError) as err:
            log.warning(f"Ignoring unreadable {self.path}: {err}")

    def save(self):
        if not self.path:
            return
        tmp = f"{self.path}.tmp"
        with open(tmp, "w") as f:
            json.dump({"clients": self.clients}, f, indent=1, sort_keys=True)
        os.replace(tmp, self.path)

    def get(self, mac):
        return {**SETTINGS, **self.clients.get(mac, {})}

    def blocked(self):
        return sorted(mac for mac, c in self.clients.items() if c.get("blocked"))

    def internet_overrides(self, default_allowed):
        """{mac: allowed} for the clients whose internet access differs from the default."""
        overrides = {}
        for mac, c in self.clients.items():
            setting = c.get("internet", "default")
            if setting in ("allow", "deny") and (setting == "allow") != default_allowed:
                overrides[mac] = setting == "allow"
        return overrides

    def update(self, mac, changes, cfg):
        """Change a client's settings (validated). Returns the names of the changed fields."""
        mac = normalize_mac(mac)
        client = self.clients.setdefault(mac, {"first_seen": self.clock()})
        changed = []
        for key, value in changes.items():
            if key not in SETTINGS:
                raise ValueError(f"unknown setting '{key}'")
            if key == "name":
                value = str(value).strip()[:64]
            elif key == "reserved_ip":
                value = self._check_ip(mac, str(value).strip(), cfg)
            elif key == "blocked":
                value = bool(value)
            elif key == "internet" and value not in INTERNET:
                raise ValueError(f"internet: one of {', '.join(INTERNET)}")
            if client.get(key, SETTINGS[key]) != value:
                client[key] = value
                changed.append(key)
        self.save()
        return changed

    def _check_ip(self, mac, ip, cfg):
        if not ip:
            return ""
        try:
            addr = ipaddress.IPv4Address(ip)
        except ValueError:
            raise ValueError(f"'{ip}' is not an IPv4 address") from None
        if cfg.mode == "l2_bridge":
            raise ValueError("the LAN's DHCP server gives the addresses: reserve it there")
        if cfg.mode == "bridge":
            # Only the DHCP range is routed to the Wi-Fi
            if not cfg.dhcp_start <= addr <= cfg.dhcp_end:
                raise ValueError(f"{ip} is not in the DHCP range, {cfg.dhcp_start} to {cfg.dhcp_end}")
        else:
            net = cfg.network
            if addr not in net or addr in (net.network_address, net.broadcast_address, cfg.gateway):
                raise ValueError(f"{ip} is not a free address in {net}")
        for other, c in self.clients.items():
            if other != mac and c.get("reserved_ip") == ip:
                raise ValueError(f"{ip} is already reserved for {c.get('name') or other}")
        return ip

    def forget(self, mac):
        self.clients.pop(normalize_mac(mac), None)
        self.save()

    def seen(self, stations, leases, relayed=None):
        """Record the connected clients and DHCP host names. Saves only when
        something new is learnt, not on every poll."""
        now = self.clock()
        new = False
        for mac in [*stations, *(relayed or {})]:
            client = self.clients.get(mac)
            if client is None:
                client = self.clients[mac] = {"first_seen": now}
                new = True
            client["last_seen"] = now
        for mac, lease in leases.items():
            if mac in self.clients and lease["hostname"] and \
                    self.clients[mac].get("hostname") != lease["hostname"]:
                self.clients[mac]["hostname"] = lease["hostname"]
                new = True
        if new:
            self.save()

    def merged(self, stations, leases, relayed=None, ipv6=None):
        """All known clients, connected first, as dicts for the UI and sensors.
        relayed: {mac: station} of the clients connected through another
        station, a range extender (see relayed_clients). ipv6: {mac: [addresses]}."""
        relayed = relayed or {}
        ipv6 = ipv6 or {}
        result = []
        for mac in set(self.clients) | set(stations) | set(leases):
            c = self.get(mac)
            sta = stations.get(mac)
            via = relayed.get(mac) if sta is None else None
            lease = leases.get(mac, {})
            hostname = lease.get("hostname") or c.get("hostname", "")
            result.append({
                "mac": mac,
                "name": c["name"] or hostname,
                "custom_name": c["name"],
                "hostname": hostname,
                "ip": lease.get("ip") or c["reserved_ip"],
                "reserved_ip": c["reserved_ip"],
                "ipv6": ipv6.get(mac, []),
                "lease_expiry": lease.get("expiry"),
                "online": sta is not None or via is not None,
                "via": via,
                "via_name": (self.get(via)["name"] or leases.get(via, {}).get("hostname")
                             or via) if via else None,
                "blocked": c["blocked"],
                "internet": c["internet"],
                "first_seen": c.get("first_seen"),
                "last_seen": self.clock() if sta or via else c.get("last_seen"),
                **(sta or {}),
            })
        result.sort(key=lambda r: (not r["online"], (r["name"] or "~").lower(), r["mac"]))
        return result


# Neighbour states of an address that answered lately
FRESH = {"REACHABLE", "DELAY", "PROBE"}


def relayed_clients(stations, leases, neighbours):
    """Clients behind a range extender (issue #46): not stations of the access
    point, but with a lease whose address the kernel reaches through a
    station's MAC address, the extender's, as extenders put theirs on the
    frames of their clients.

    Returns ({mac: station}, [addresses to nudge]): the connected ones, and
    the ones with a stale neighbour entry to check again (netsetup.nudge)."""
    relayed, stale = {}, []
    for mac, lease in leases.items():
        if mac in stations or not lease.get("ip"):
            continue
        n = neighbours.get(lease["ip"])
        if not n:
            continue
        if FRESH & set(n["state"]):
            if n["lladdr"] in stations and n["lladdr"] != mac:
                relayed[mac] = n["lladdr"]
        elif "STALE" in n["state"]:
            stale.append(lease["ip"])
    return relayed, stale
