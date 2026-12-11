"""Preparing the host's network: the Wi-Fi interface, forwarding, the upstream."""

import ipaddress
import json
import logging
import os
import struct
import subprocess
import time

from config import ConfigError

log = logging.getLogger(__name__)

RFKILL_TYPE_WLAN = 1
RFKILL_OP_CHANGE_ALL = 3


def run(args, check=False):
    result = subprocess.run(args, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"{' '.join(args)}: {result.stderr.strip() or result.stdout.strip()}")
    return result


def wifi_interfaces():
    """Names of the wireless interfaces, from sysfs."""
    try:
        return sorted(n for n in os.listdir("/sys/class/net")
                      if os.path.exists(f"/sys/class/net/{n}/wireless")
                      or os.path.exists(f"/sys/class/net/{n}/phy80211"))
    except OSError:
        return []


def check_interface(name):
    available = wifi_interfaces()
    if name not in available:
        raise ConfigError(f"interface: no Wi-Fi interface '{name}'. Available: "
                          f"{', '.join(available) or 'none found'}")


def unblock_wifi(device="/dev/rfkill"):
    """Undo an rfkill soft block, as `rfkill unblock wlan` does: Home Assistant
    OS may boot with Wi-Fi blocked."""
    # struct rfkill_event: idx (u32), type (u8), op (u8), soft (u8), hard (u8)
    event = struct.pack("=IBBBB", 0, RFKILL_TYPE_WLAN, RFKILL_OP_CHANGE_ALL, 0, 0)
    try:
        with open(device, "wb", buffering=0) as f:
            f.write(event)
    except OSError as err:
        log.warning(f"Could not unblock Wi-Fi with rfkill ({err}); if the access point "
                    "does not start, Wi-Fi may be blocked")


def set_managed(interface, managed):
    """Tell NetworkManager (through the host's D-Bus) to leave the interface to us, or take it back."""
    result = run(["nmcli", "device", "set", interface, "managed", "yes" if managed else "no"])
    if result.returncode != 0:
        log.warning(f"NetworkManager did not {'take back' if managed else 'release'} "
                    f"{interface}: {result.stderr.strip()}")


def wait_unmanaged(interface, timeout=10):
    """Wait until NetworkManager has let go of the interface (and its
    wpa_supplicant with it): hostapd can't use it before."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = run(["nmcli", "-t", "-f", "DEVICE,STATE", "device", "status"])
        states = dict(line.split(":", 1) for line in result.stdout.splitlines() if ":" in line)
        if result.returncode != 0 or states.get(interface, "unmanaged").startswith("unmanaged"):
            return True
        time.sleep(0.5)
    log.warning(f"NetworkManager still manages {interface}")
    return False


def addresses():
    """[(interface, IPv4Interface)] of all the host's IPv4 addresses."""
    result = run(["ip", "-j", "-4", "addr", "show"])
    try:
        data = json.loads(result.stdout or "[]")
    except ValueError:
        return []
    return [(link["ifname"], ipaddress.IPv4Interface(f"{a['local']}/{a['prefixlen']}"))
            for link in data for a in link.get("addr_info", [])]


def check_overlap(cfg, host_addresses):
    """The clients' network must not overlap another network of the host,
    e.g. the LAN: the host would no longer know where to send packets."""
    for name, iface in host_addresses:
        if name != cfg.interface and iface.network.overlaps(cfg.network):
            raise ConfigError(f"address: the network {cfg.network} overlaps {iface.network} of "
                              f"{name}. Use another one, e.g. 192.168.50.1")


def _default_routes():
    result = run(["ip", "-j", "-4", "route", "show", "default"])
    try:
        routes = json.loads(result.stdout or "[]")
    except ValueError:
        routes = []
    return sorted(routes, key=lambda r: r.get("metric", 0))


def default_route_interface():
    routes = _default_routes()
    return routes[0]["dev"] if routes else None


def default_gateway(interface):
    """The LAN's router: the gateway of the default route through interface."""
    for route in _default_routes():
        if route.get("dev") == interface and route.get("gateway"):
            return ipaddress.IPv4Address(route["gateway"])
    return None


def interface_address(interface, host_addresses):
    """The first IPv4Interface of interface, or None."""
    return next((iface for name, iface in host_addresses if name == interface), None)


def setup_address(cfg):
    iface = cfg.interface
    run(["ip", "link", "set", iface, "down"])
    run(["ip", "addr", "flush", "dev", iface])
    # Bridge mode: the host's LAN address, also on the Wi-Fi so dnsmasq serves
    # the LAN's network there, but without a route: the LAN stays on the
    # upstream interface, and only the DHCP range is routed to the Wi-Fi.
    extra = ["noprefixroute"] if cfg.mode == "bridge" else []
    run(["ip", "addr", "add", str(cfg.address), "dev", iface, *extra], check=True)
    run(["ip", "link", "set", iface, "up"])


def add_pool_routes(cfg):
    """Bridge mode: route the clients' addresses to the Wi-Fi. Called again
    after hostapd (re)starts, as taking the interface down drops them."""
    for net in cfg.pool:
        run(["ip", "route", "replace", str(net), "dev", cfg.interface, "src", str(cfg.address.ip)])


def set_proxy_arp(interface, value):
    """Answer ARP requests for addresses routed through another interface:
    how the Wi-Fi and the LAN become one network in bridge mode, while the
    host's own network setup stays as it is. Returns the old value."""
    path = f"/proc/sys/net/ipv4/conf/{interface}/proxy_arp"
    try:
        with open(path) as f:
            old = int(f.read().strip())
        with open(path, "w") as f:
            f.write(str(value))
    except (OSError, ValueError) as err:
        raise RuntimeError(f"Cannot turn on proxy ARP on {interface}: {err}") from None
    try:
        # Answer right away rather than after up to 0.8 s
        with open(f"/proc/sys/net/ipv4/neigh/{interface}/proxy_delay", "w") as f:
            f.write("0")
    except OSError:
        pass
    return old


def restore_proxy_arp(interface, old):
    if old is None:
        return
    try:
        with open(f"/proc/sys/net/ipv4/conf/{interface}/proxy_arp", "w") as f:
            f.write(str(old))
    except OSError as err:
        log.warning(f"Could not restore proxy ARP on {interface}: {err}")


def teardown_address(interface):
    run(["ip", "addr", "flush", "dev", interface])
    run(["ip", "link", "set", interface, "down"])


def enable_forwarding():
    """IPv4 forwarding, for the LAN and the internet. Docker usually has it on already."""
    path = "/proc/sys/net/ipv4/ip_forward"
    try:
        with open(path) as f:
            if f.read().strip() == "1":
                return True
        with open(path, "w") as f:
            f.write("1")
        return True
    except OSError as err:
        log.warning(f"Cannot enable IPv4 forwarding ({err}): clients get no LAN or internet")
        return False
