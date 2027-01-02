"""The app's options (/data/options.json), validated into a Config."""

import ipaddress
import json
import re
from dataclasses import dataclass, field

MODES = ("router", "bridge", "l2_bridge")
BANDS = ("2.4", "5")
DEFAULT_CHANNEL = {"2.4": 6, "5": 36}


class ConfigError(ValueError):
    """An option has an invalid value; the message says which and why."""


@dataclass
class Config:
    interface: str
    ssid: str
    passphrase: str
    band: str = "2.4"
    channel: int = 6
    country: str = ""
    hide_ssid: bool = False
    client_isolation: bool = False
    mode: str = "router"
    # Router mode
    address: ipaddress.IPv4Interface = ipaddress.IPv4Interface("192.168.50.1/24")
    dhcp_start: ipaddress.IPv4Address = ipaddress.IPv4Address("192.168.50.100")
    dhcp_end: ipaddress.IPv4Address = ipaddress.IPv4Address("192.168.50.200")
    lease_hours: int = 24
    dns_servers: list = field(default_factory=list)
    client_internet: bool = False
    client_lan: bool = False
    # "" = the interface of the default route
    upstream_interface: str = ""
    # The bridge modes: the LAN's router, found when starting
    lan_gateway: ipaddress.IPv4Address = None
    # IPv6 (router mode): the clients' /64, None until the app picks a ULA one
    ipv6: bool = False
    ipv6_prefix: ipaddress.IPv6Network = None
    device_trackers: bool = False
    hostapd_options: list = field(default_factory=list)
    dnsmasq_options: list = field(default_factory=list)
    log_level: str = "info"

    @property
    def network(self):
        return self.address.network

    @property
    def gateway(self):
        """The clients' gateway: the host, or in the bridge modes the LAN's router."""
        return self.address.ip if self.mode == "router" else self.lan_gateway

    @property
    def address6(self):
        """The AP's IPv6 address: ::1 of the prefix."""
        return ipaddress.IPv6Interface(f"{self.ipv6_prefix[1]}/{self.ipv6_prefix.prefixlen}")

    @property
    def pool(self):
        """The DHCP range as networks, for routes."""
        return list(ipaddress.summarize_address_range(self.dhcp_start, self.dhcp_end))


def _str(options, key, default=""):
    value = options.get(key, default)
    return default if value is None else str(value).strip()


def _bool(options, key, default=False):
    value = options.get(key, default)
    return value if isinstance(value, bool) else str(value).lower() in ("1", "true", "yes", "on")


def _ip(value, what):
    try:
        return ipaddress.IPv4Address(str(value).strip().strip("'\""))
    except ValueError:
        raise ConfigError(f"{what}: '{value}' is not an IPv4 address, e.g. 192.168.50.1") from None


def _lines(options, key):
    """A list option of extra config lines: no newlines, which would inject more lines."""
    lines = [str(v).strip() for v in options.get(key) or [] if str(v).strip()]
    for line in lines:
        if "\n" in line or "\r" in line:
            raise ConfigError(f"{key}: one line per entry")
    return lines


def default_dhcp_range(address):
    """A DHCP range in the network of address, avoiding address itself:
    .100 to .200 in a /24, the upper half of smaller networks."""
    net = address.network
    size = net.num_addresses
    if size >= 256:
        start, end = net.network_address + 100, net.network_address + 200
    else:
        start, end = net.network_address + size // 2, net.broadcast_address - 1
    if start <= address.ip <= end:
        # Keep the range on one side of the AP's address
        start = address.ip + 1
    return start, end


def parse(options):
    """Validate the options dict into a Config. Raises ConfigError."""
    interface = _str(options, "interface")
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,15}", interface or "-"):
        raise ConfigError(f"interface: '{interface}' is not a network interface name")

    ssid = _str(options, "ssid")
    if not 1 <= len(ssid.encode()) <= 32 or "\n" in ssid:
        raise ConfigError("ssid: set the network name, up to 32 bytes")

    passphrase = str(options.get("passphrase") or "")
    if not (8 <= len(passphrase) <= 63 and passphrase.isascii() and passphrase.isprintable()) \
            and not re.fullmatch(r"[0-9a-fA-F]{64}", passphrase):
        raise ConfigError("passphrase: 8 to 63 characters (letters, digits, symbols), "
                          "or 64 hexadecimal digits")

    band = _str(options, "band", "2.4")
    if band not in BANDS:
        raise ConfigError(f"band: one of {', '.join(BANDS)}")
    channel = int(options.get("channel") or 0) or DEFAULT_CHANNEL[band]
    if band == "2.4" and not 1 <= channel <= 14:
        raise ConfigError("channel: 1 to 14 on the 2.4 GHz band (0 for the default, 6)")
    if band == "5" and not 32 <= channel <= 177:
        raise ConfigError("channel: 36 to 177 on the 5 GHz band (0 for the default, 36)")

    country = _str(options, "country").upper()
    if country and not re.fullmatch(r"[A-Z]{2}", country):
        raise ConfigError("country: a two-letter country code, e.g. NL, or empty")

    mode = _str(options, "mode", "router")
    if mode not in MODES:
        raise ConfigError(f"mode: one of {', '.join(MODES)}")

    if mode == "bridge":
        start, end = _bridge_range(options)
        # The real address, the host's on the LAN, is known when starting: see bridge_to
        iface = ipaddress.IPv4Interface(start)
    elif mode == "l2_bridge":
        # The LAN's own DHCP server gives the addresses; the host's is known when starting
        iface = start = end = None
    else:
        iface, start, end = _router_network(options)

    lease_hours = int(options.get("lease_hours") or 24)
    if lease_hours < 1:
        raise ConfigError("lease_hours: at least 1")

    dns_servers = [str(_ip(s, "dns_servers")) for s in options.get("dns_servers") or []]

    ipv6_prefix = _ipv6_prefix(_str(options, "ipv6_prefix"))

    return Config(
        interface=interface, ssid=ssid, passphrase=passphrase, band=band, channel=channel,
        country=country, hide_ssid=_bool(options, "hide_ssid"),
        client_isolation=_bool(options, "client_isolation"), mode=mode,
        address=iface, dhcp_start=start, dhcp_end=end, lease_hours=lease_hours,
        dns_servers=dns_servers, client_internet=_bool(options, "client_internet"),
        client_lan=_bool(options, "client_lan"),
        upstream_interface=_str(options, "upstream_interface"),
        ipv6=_bool(options, "ipv6"), ipv6_prefix=ipv6_prefix,
        device_trackers=_bool(options, "device_trackers"),
        hostapd_options=_lines(options, "hostapd_options"),
        dnsmasq_options=_lines(options, "dnsmasq_options"),
        log_level=_str(options, "log_level", "info"),
    )


def _ipv6_prefix(value):
    """The clients' IPv6 network: a /64, as SLAAC needs. None: the app picks one."""
    if not value:
        return None
    try:
        net = ipaddress.IPv6Network(value.strip("'\""), strict=False)
    except ValueError:
        raise ConfigError(f"ipv6_prefix: '{value}' is not an IPv6 network, e.g. "
                          "fd12:3456:789a:1::/64") from None
    if net.prefixlen != 64:
        raise ConfigError("ipv6_prefix: a /64 network, e.g. fd12:3456:789a:1::/64")
    if net.is_link_local or net.is_multicast or net.is_loopback or net.is_unspecified:
        raise ConfigError(f"ipv6_prefix: {net} can't be the clients' network")
    return net


def ula_prefix(path):
    """A random IPv6 unique local /64 (RFC 4193), the same each time: kept in path."""
    try:
        with open(path) as f:
            return _ipv6_prefix(f.read().strip())
    except (OSError, ConfigError):
        pass
    import secrets
    global_id = secrets.randbits(40)
    net = ipaddress.IPv6Network(((0xfd << 120) | (global_id << 80), 64))
    with open(path, "w") as f:
        f.write(f"{net}\n")
    return net


def _bridge_range(options):
    """Bridge mode: the clients get addresses of the LAN, from a range that
    the LAN's own DHCP server must not use."""
    if not (_str(options, "dhcp_start") and _str(options, "dhcp_end")):
        raise ConfigError("bridge mode needs dhcp_start and dhcp_end: a range of your LAN's "
                          "addresses that its router doesn't give out, e.g. 192.168.1.230 "
                          "to 192.168.1.250")
    start = _ip(options["dhcp_start"], "dhcp_start")
    end = _ip(options["dhcp_end"], "dhcp_end")
    if start > end:
        raise ConfigError("dhcp_start must not be after dhcp_end")
    return start, end


def bridge_to(cfg, lan, gateway):
    """Bridge mode, when starting: the clients join the network of lan (the
    host's address on the upstream interface), with gateway (the LAN's router)
    as theirs. Checks the DHCP range against them. Raises ConfigError."""
    if lan is None:
        raise ConfigError("bridge mode: the upstream interface has no IPv4 address")
    if gateway is None:
        raise ConfigError("bridge mode: no default gateway on the upstream interface")
    net = lan.network
    for name, ip in (("dhcp_start", cfg.dhcp_start), ("dhcp_end", cfg.dhcp_end)):
        if ip not in net or ip in (net.network_address, net.broadcast_address):
            raise ConfigError(f"{name}: {ip} is not a host address of the LAN, {net}")
    for what, ip in (("Home Assistant's address", lan.ip), ("the LAN's router", gateway)):
        if cfg.dhcp_start <= ip <= cfg.dhcp_end:
            raise ConfigError(f"the DHCP range {cfg.dhcp_start}-{cfg.dhcp_end} includes "
                              f"{what}, {ip}")
    cfg.address = lan
    cfg.lan_gateway = gateway


def _router_network(options):
    """Router mode: the clients' own network and DHCP range."""
    netmask = _str(options, "netmask", "255.255.255.0")
    address = _str(options, "address", "192.168.50.1")
    ip = _ip(address, "address")
    try:
        iface = ipaddress.IPv4Interface(f"{ip}/{netmask}")
    except ValueError:
        raise ConfigError(f"netmask: '{netmask}' is not a netmask, e.g. 255.255.255.0") from None
    if iface.network.prefixlen > 29:
        raise ConfigError("netmask: the network needs room for clients, at most 255.255.255.248")
    if iface.ip in (iface.network.network_address, iface.network.broadcast_address):
        raise ConfigError(f"address: {iface.ip} is the network's own address, use e.g. "
                          f"{iface.network.network_address + 1}")

    start, end = default_dhcp_range(iface)
    if _str(options, "dhcp_start"):
        start = _ip(options["dhcp_start"], "dhcp_start")
    if _str(options, "dhcp_end"):
        end = _ip(options["dhcp_end"], "dhcp_end")
    for name, ip in (("dhcp_start", start), ("dhcp_end", end)):
        if ip not in iface.network or ip in (iface.network.network_address, iface.network.broadcast_address):
            raise ConfigError(f"{name}: {ip} is not a host address in {iface.network}")
    if start > end:
        raise ConfigError("dhcp_start must not be after dhcp_end")
    if start <= iface.ip <= end:
        raise ConfigError(f"the DHCP range {start}-{end} includes the address {iface.ip}")
    return iface, start, end


def load(path="/data/options.json"):
    with open(path) as f:
        return parse(json.load(f))
