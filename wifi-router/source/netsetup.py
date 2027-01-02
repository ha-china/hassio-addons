"""Preparing the host's network: the Wi-Fi interface, forwarding, the upstream."""

import ipaddress
import json
import logging
import os
import socket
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


def ipv6_enabled(interface):
    """IPv6 is not disabled on the interface (disable_ipv6, which the app
    can't change: /proc/sys is read-only in its container)."""
    try:
        with open(f"/proc/sys/net/ipv6/conf/{interface}/disable_ipv6") as f:
            return f.read().strip() == "0"
    except OSError:
        return False


def ipv6_forwarding():
    try:
        with open("/proc/sys/net/ipv6/conf/all/forwarding") as f:
            return f.read().strip() == "1"
    except OSError:
        return False


def ipv6_default_route(interface):
    """The host reaches the IPv6 internet through interface."""
    result = run(["ip", "-j", "-6", "route", "show", "default"])
    try:
        routes = json.loads(result.stdout or "[]")
    except ValueError:
        return False
    return any(r.get("dev") == interface for r in routes)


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


def clear_address(interface):
    run(["ip", "link", "set", interface, "down"])
    run(["ip", "addr", "flush", "dev", interface])


def setup_address(cfg):
    iface = cfg.interface
    clear_address(iface)
    # Bridge mode: the host's LAN address, also on the Wi-Fi so dnsmasq serves
    # the LAN's network there, but without a route: the LAN stays on the
    # upstream interface, and only the DHCP range is routed to the Wi-Fi.
    extra = ["noprefixroute"] if cfg.mode == "bridge" else []
    run(["ip", "addr", "add", str(cfg.address), "dev", iface, *extra], check=True)
    run(["ip", "link", "set", iface, "up"])
    add_address6(cfg)


def link_local(mac):
    """The EUI-64 link-local address of a MAC address, as the kernel makes it."""
    b = bytes.fromhex(mac.replace(":", ""))
    eui = bytes([b[0] ^ 0x02]) + b[1:3] + b"\xff\xfe" + b[3:6]
    return ipaddress.IPv6Interface((int.from_bytes(b"\xfe\x80" + bytes(6) + eui, "big"), 64))


def add_address6(cfg):
    """Router mode with IPv6: the AP's IPv6 address, and a link-local one,
    which router advertisements come from: NetworkManager turns the kernel's
    off (addr_gen_mode), and doesn't make one on an interface it leaves alone.
    Called again after hostapd (re)starts: taking the interface down drops
    IPv6 addresses."""
    if not cfg.ipv6 or cfg.mode != "router":
        return
    addresses = [str(cfg.address6)]
    try:
        with open(f"/sys/class/net/{cfg.interface}/address") as f:
            addresses.append(str(link_local(f.read().strip())))
    except (OSError, ValueError) as err:
        log.warning(f"No link-local address for {cfg.interface}: {err}")
    for address in addresses:
        # nodad: usable right away, and the only router on this network
        result = run(["ip", "-6", "addr", "replace", address, "dev", cfg.interface, "nodad"])
        if result.returncode != 0:
            log.warning(f"Could not add {address} to {cfg.interface}: {result.stderr.strip()}")


def add_pool_routes(cfg):
    """Bridge mode: route the clients' addresses to the Wi-Fi. Called again
    after hostapd (re)starts, as taking the interface down drops them."""
    for net in cfg.pool:
        run(["ip", "route", "replace", str(net), "dev", cfg.interface, "src", str(cfg.address.ip)])


# rtnetlink, to change an interface's IPv4 settings without /proc/sys, which
# is read-only in the app's container (issue #47)
NETLINK_ROUTE = 0
RTM_SETLINK = 19
NLM_F_REQUEST = 0x1
NLM_F_ACK = 0x4
NLMSG_ERROR = 2
IFLA_AF_SPEC = 26
IFLA_INET_CONF = 1
IPV4_DEVCONF_PROXY_ARP = 3


def _nlattr(kind, payload):
    attr = struct.pack("=HH", 4 + len(payload), kind) + payload
    return attr + b"\0" * (-len(attr) % 4)


def set_devconf(interface, option, value):
    """Set one of an interface's IPv4 settings (an IPV4_DEVCONF_* option, e.g.
    proxy_arp) through rtnetlink, as /proc/sys/net/ipv4/conf/<interface>/
    would. Needs CAP_NET_ADMIN. Raises OSError."""
    index = socket.if_nametoindex(interface)
    conf = _nlattr(IFLA_INET_CONF, _nlattr(option, struct.pack("=I", value)))
    # struct ifinfomsg: family, pad, type, index, flags, change
    body = struct.pack("=BxHiII", socket.AF_UNSPEC, 0, index, 0, 0) + \
        _nlattr(IFLA_AF_SPEC | 0x8000, _nlattr(socket.AF_INET, conf))  # NLA_F_NESTED
    message = struct.pack("=IHHII", 16 + len(body), RTM_SETLINK, NLM_F_REQUEST | NLM_F_ACK,
                          1, 0) + body
    with socket.socket(socket.AF_NETLINK, socket.SOCK_RAW, NETLINK_ROUTE) as sock:
        sock.settimeout(5)
        sock.sendto(message, (0, 0))
        reply = sock.recv(65536)
    length, kind = struct.unpack_from("=IH", reply)
    if kind != NLMSG_ERROR:
        raise OSError(f"unexpected netlink reply {kind}")
    (error,) = struct.unpack_from("=i", reply, 16)
    if error:
        raise OSError(-error, os.strerror(-error))


def _proxy_arp_path(interface):
    return f"/proc/sys/net/ipv4/conf/{interface}/proxy_arp"


def get_proxy_arp(interface):
    """The interface's proxy_arp setting, or None. Reading /proc/sys works
    also where it is read-only."""
    try:
        with open(_proxy_arp_path(interface)) as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return None


def _write_proxy_arp(interface, value):
    try:
        with open(_proxy_arp_path(interface), "w") as f:
            f.write(str(value))
    except OSError as err:
        # Read-only file system: the container's /proc/sys, issue #47
        try:
            set_devconf(interface, IPV4_DEVCONF_PROXY_ARP, value)
        except OSError as nl_err:
            raise OSError(f"{err}; through netlink: {nl_err}") from None


def set_proxy_arp(interface, value):
    """Answer ARP requests for addresses routed through another interface:
    how the Wi-Fi and the LAN become one network in bridge mode, while the
    host's own network setup stays as it is. Returns the old value."""
    old = get_proxy_arp(interface)
    try:
        _write_proxy_arp(interface, value)
    except OSError as err:
        raise RuntimeError(f"Cannot turn on proxy ARP on {interface}: {err}") from None
    # Answer right away rather than after up to 0.8 s
    run(["ip", "ntable", "change", "name", "arp_cache", "dev", interface, "proxy_delay", "0"])
    return old


def restore_proxy_arp(interface, old):
    if old is None:
        return
    try:
        _write_proxy_arp(interface, old)
    except OSError as err:
        log.warning(f"Could not restore proxy ARP on {interface}: {err}")


def neighbours(interface):
    """{ip: {"lladdr": mac or None, "state": [..]}} of the interface's IPv4
    neighbour (ARP) table."""
    result = run(["ip", "-j", "-4", "neigh", "show", "dev", interface])
    try:
        data = json.loads(result.stdout or "[]")
    except ValueError:
        return {}
    return {n["dst"]: {"lladdr": (n.get("lladdr") or "").lower() or None,
                       "state": n.get("state", [])}
            for n in data if "dst" in n}


def neighbours6(interface):
    """{mac: [IPv6 addresses]} of the interface's IPv6 neighbours, without
    the link-local ones."""
    result = run(["ip", "-j", "-6", "neigh", "show", "dev", interface])
    try:
        data = json.loads(result.stdout or "[]")
    except ValueError:
        return {}
    found = {}
    for n in data:
        mac, ip = (n.get("lladdr") or "").lower(), n.get("dst", "")
        if not mac or not ip or "FAILED" in n.get("state", []):
            continue
        try:
            if ipaddress.IPv6Address(ip).is_link_local:
                continue
        except ValueError:
            continue
        found.setdefault(mac, []).append(ip)
    return {mac: sorted(ips) for mac, ips in found.items()}


def nudge(ips):
    """Send each address an empty UDP datagram (to the discard port): the
    kernel then checks a stale neighbour entry again with ARP, so the next
    neighbours() tells whether the device still answers."""
    if not ips:
        return
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setblocking(False)
        for ip in ips:
            try:
                sock.sendto(b"", (ip, 9))
            except OSError:
                pass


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
