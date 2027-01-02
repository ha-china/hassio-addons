"""l2_bridge mode: the Wi-Fi and the LAN as one Ethernet network, without
touching the host's own connection.

The usual way, moving the host's address to a bridge that has both interfaces,
isn't possible on Home Assistant OS: its NetworkManager is set not to manage
bridges. So the Ethernet interface stays as it is, with the host's address, and
tc filters next to it pass on the frames of the Wi-Fi devices:

    LAN ── Ethernet (host's address) ══ tc ══ wr-up ── wr-lan ─ br-wifi ─ Wi-Fi
                    ╚══════════════════ tc ═══════════════════════════════╝

- Between the devices and the LAN: through br-wifi, where iptables can filter.
  A veth pair links it to the Ethernet interface.
- Between the devices and the host: directly, as if they came in from the LAN.

Where the kernel lacks the tc modules, BPF programs do the same: see tcx.py.

The host keeps its connection whatever happens here, and all of it is gone
after a reboot."""

import logging
import os
import threading

import netsetup
import tcx
from config import ConfigError

log = logging.getLogger(__name__)

BRIDGE = "br-wifi"
# The veth pair: PORT is in the bridge, UPLINK next to the Ethernet interface
PORT = "wr-lan"
UPLINK = "wr-up"
# On the frames the filters pass on, so that they aren't passed on again
MARK = "0x5752"
MULTICAST = "01:00:00:00:00:00/01:00:00:00:00:00"
# The preference of the filters for the devices' addresses
CLIENT_PREF = "20"


def _tc(*args, check=True):
    return netsetup.run(["tc", *args], check=check)


def _ip(*args, check=True):
    return netsetup.run(["ip", *args], check=check)


def _sysfs(interface, name):
    try:
        with open(f"/sys/class/net/{interface}/{name}") as f:
            return f.read().strip()
    except OSError:
        return None


def check_upstream(interface):
    if interface in netsetup.wifi_interfaces():
        raise ConfigError(f"l2_bridge mode: Home Assistant is on the LAN through Wi-Fi "
                          f"({interface}), which can't be bridged. Connect it with a cable, "
                          "or use router mode")
    if _sysfs(interface, "type") != "1":
        raise ConfigError(f"l2_bridge mode: {interface} is not an Ethernet interface")


def host_filters(interface, wifi, mac):
    """The tc filters, as argument lists. mac: the Ethernet interface's."""
    def rule(dev, direction, pref, match, *actions):
        return ["filter", "add", "dev", dev, direction, "protocol", "all", "pref", pref,
                *match, *actions]
    marked = ["handle", MARK, "fw"]
    to_host = ["flower", "dst_mac", mac]
    multicast = ["flower", "dst_mac", MULTICAST]
    mark = ["action", "skbedit", "mark", MARK, "pipe"]
    # Their destination isn't the Wi-Fi interface's own address, so the kernel
    # took them for another host's ("ptype")
    for_host = ["action", "skbedit", "mark", MARK, "ptype", "host", "pipe"]
    # Done with the mark: the host's own rules must not see it
    accept = ["action", "skbedit", "mark", "0", "pass"]

    def send(how, dev, *then):
        return ["action", "mirred", *how.split(), "dev", dev, *then]
    return [
        # From the LAN: what isn't for the host alone also goes to the bridge.
        # Copies, as the host may have others listening (e.g. macvlan)
        rule(interface, "ingress", "1", marked, *accept),
        rule(interface, "ingress", "2", to_host, *accept),
        rule(interface, "ingress", "3", ["matchall"], *send("egress mirror", UPLINK, "pass")),
        # From the host: multicast to the devices too. Unicast: see set_clients
        rule(interface, "egress", "1", marked, *accept),
        rule(interface, "egress", "2", multicast, *send("egress mirror", wifi, "pass")),
        # From the devices to the host: as if it came in from the LAN
        rule(wifi, "ingress", "1", to_host, *for_host, *send("ingress redirect", interface)),
        rule(wifi, "ingress", "2", multicast, *mark, *send("ingress mirror", interface, "pass")),
        # From the devices to the LAN, when the bridge's firewall let it pass
        rule(UPLINK, "ingress", "1", ["matchall"], *mark, *send("egress redirect", interface)),
        # The host gets the devices' traffic above, not through the bridge
        # too. It does get the Wi-Fi's authentication (EAPOL), for hostapd
        *(["filter", "add", "dev", BRIDGE, "ingress", "protocol", protocol, "pref", pref,
           "matchall", "action", "skbedit", "mark", "0", "drop"]
          for pref, protocol in (("1", "ip"), ("2", "arp"), ("3", "ipv6"))),
    ]


class TcFilters:
    # iptables matches the bridge's ports and the devices' MAC addresses
    marks = False

    def __init__(self, interface, wifi, mac):
        self.interface = interface
        self.wifi = wifi
        self._mac = mac
        self._clients = {}

    def start(self):
        """Raises RuntimeError."""
        for link in (self.interface, self.wifi, UPLINK, BRIDGE):
            _tc("qdisc", "replace", "dev", link, "clsact")
        for args in host_filters(self.interface, self.wifi, self._mac):
            _tc(*args)

    def stop(self):
        for link in (self.interface, self.wifi, UPLINK, BRIDGE):
            _tc("qdisc", "del", "dev", link, "clsact", check=False)
        self._clients = {}

    def add_client(self, mac):
        """Raises RuntimeError."""
        handle = next(n for n in range(1, 65536) if n not in self._clients.values())
        _tc("filter", "add", "dev", self.interface, "egress", "protocol", "all",
            "pref", CLIENT_PREF, "handle", str(handle), "flower", "dst_mac", mac,
            "action", "mirred", "egress", "redirect", "dev", self.wifi)
        self._clients[mac] = handle

    def remove_client(self, mac):
        _tc("filter", "del", "dev", self.interface, "egress", "protocol", "all",
            "pref", CLIENT_PREF, "handle", str(self._clients.pop(mac)), "flower", check=False)

    def set_internet(self, overrides):
        """Nothing to do: iptables knows the devices by their MAC address."""


class LanBridge:
    def __init__(self, interface, wifi):
        self.interface = interface
        self.wifi = wifi
        self.filters = None
        self._promisc = False
        self._clients = set()
        self._lock = threading.Lock()

    def start(self):
        """Raises RuntimeError, after undoing what it did."""
        # An empty one may be left from a run that was cut short
        if any(_tc("filter", "show", "dev", self.interface, direction, check=False).stdout.strip()
               for direction in ("ingress", "egress")):
            raise ConfigError(f"l2_bridge mode: {self.interface} has tc filters of something "
                              "else (clsact), which this mode needs for itself")
        try:
            _ip("link", "add", BRIDGE, "type", "bridge", "stp_state", "0", "mcast_snooping", "0")
            _ip("link", "add", PORT, "type", "veth", "peer", "name", UPLINK)
            # For clean_up
            _ip("link", "set", UPLINK, "alias", self.interface)
            for link in (BRIDGE, PORT, UPLINK):
                netsetup.run(["nmcli", "device", "set", link, "managed", "no"])
                # Only for passing on frames: no addresses, no ARP answers
                _ip("link", "set", link, "addrgenmode", "none", "arp", "off")
            _ip("link", "set", PORT, "master", BRIDGE)
            self._start_filters()
            for link in (BRIDGE, PORT, UPLINK):
                _ip("link", "set", link, "up")
            # Also receive the frames for the devices' addresses. Even if it
            # is on already: that may be for a program that ends, e.g. tcpdump
            self._promisc = True
            _ip("link", "set", self.interface, "promisc", "on")
        except RuntimeError as err:
            self.stop()
            raise RuntimeError(f"l2_bridge mode: {err}. This host's kernel may lack the features "
                               "it needs; use router or bridge mode") from None

    def _start_filters(self):
        """With tc, or where the kernel lacks its modules, with BPF programs."""
        mac = _sysfs(self.interface, "address")
        self.filters = TcFilters(self.interface, self.wifi, mac)
        try:
            self.filters.start()
            return
        except RuntimeError as err:
            tc_error = err
            self.filters.stop()
        self.filters = tcx.BpfFilters(self.interface, self.wifi, UPLINK, BRIDGE, mac, int(MARK, 16))
        try:
            self.filters.start()
        except RuntimeError as err:
            raise RuntimeError(f"{tc_error}; {err}") from None
        log.info("Bridging with BPF: this host's kernel lacks traffic control (tc) modules")

    def stop(self):
        # In this order: clean_up finds a stop that was cut short by the bridge
        if self._promisc:
            _ip("link", "set", self.interface, "promisc", "off", check=False)
            self._promisc = False
        if self.filters:
            self.filters.stop()
        for link in (UPLINK, BRIDGE):
            _ip("link", "del", link, check=False)
        self._clients = set()

    def set_clients(self, macs):
        """The connected devices: what the host sends to them goes to the Wi-Fi."""
        with self._lock:
            for mac in self._clients - set(macs):
                self.filters.remove_client(mac)
                self._clients.discard(mac)
            for mac in set(macs) - self._clients:
                try:
                    self.filters.add_client(mac)
                    self._clients.add(mac)
                except RuntimeError as err:
                    log.warning(f"Home Assistant can't reach {mac}: {err}")


def clean_up(wifi):
    """Remove what a run that didn't get to stop() left behind, however far it
    got: killed while it started, or while it stopped."""
    links = os.listdir("/sys/class/net")
    if not {BRIDGE, PORT, UPLINK} & set(links):
        return
    log.info("Removing the bridge of a run that was cut short")
    # BPF programs are gone with the run, but not this
    upstream = _sysfs(UPLINK, "ifalias")
    if upstream in links:
        _ip("link", "set", upstream, "promisc", "off", check=False)
    for interface in links:
        if interface in (wifi, BRIDGE, PORT, UPLINK):
            continue
        filters = "".join(_tc("filter", "show", "dev", interface, direction, check=False).stdout
                          for direction in ("ingress", "egress"))
        # Ours, by the mark: see host_filters
        if MARK in filters:
            left = LanBridge(interface, wifi)
            left.filters = TcFilters(interface, wifi, None)
            left._promisc = True
            left.stop()
    LanBridge(BRIDGE, wifi).stop()


def bridge_filtered(ipv6=False):
    """Whether iptables sees what the bridge forwards (br_netfilter)."""
    path = f"/proc/sys/net/bridge/bridge-nf-call-ip{'6' if ipv6 else ''}tables"
    try:
        with open(path) as f:
            return f.read().strip() == "1"
    except OSError:
        return False
