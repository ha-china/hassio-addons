"""iptables rules: what the clients may reach.

The rules live in chains of their own, jumped to from the top of FORWARD and
POSTROUTING, so that Docker's rules (FORWARD's policy is DROP on Home Assistant
OS) don't get in the way, and so that removing them leaves the host as it was.

Only traffic between the Wi-Fi and the upstream interface (LAN and internet)
is filtered. The LAN may reach the clients; the clients may reach the LAN and
the internet only as configured. The clients can always reach Home Assistant itself and its apps,
e.g. the MQTT broker: that traffic goes to the host (INPUT) or to the Docker
networks, which these chains leave alone.
"""

import ipaddress
import logging
import subprocess

log = logging.getLogger(__name__)

FORWARD_CHAIN = "WIFI-ROUTER"
NAT_CHAIN = "WIFI-ROUTER-NAT"
TEST_CHAIN = "WIFI-ROUTER-TEST"
# Destinations taken as LAN rather than internet
PRIVATE_NETWORKS = ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "100.64.0.0/10",
                    "169.254.0.0/16")
# The same for IPv6: unique local addresses
PRIVATE_NETWORKS6 = ("fc00::/7",)
# In l2_bridge mode the clients' broadcasts, multicast (e.g. mDNS) and IPv6
# link-local traffic reach the LAN too
BRIDGED_NETWORKS = (*PRIVATE_NETWORKS, "224.0.0.0/4", "255.255.255.255/32")
BRIDGED_NETWORKS6 = (*PRIVATE_NETWORKS6, "fe80::/10", "ff00::/8")
# Where the BPF programs of tcx.py mark the frames: from the LAN, and from a
# device whose internet access is the default, or its own. In the modes that
# route, only the last two
MARK_LAN = 0x5750
MARK_WIFI, MARK_WIFI_ALLOWED, MARK_WIFI_DENIED = 0x5760, 0x5761, 0x5762
MARK_WIFI_ANY = f"{MARK_WIFI:#x}/0xfff0"


def forward_rules(cfg, upstream, internet_overrides, ipv6=False, marks_on=None):
    """The rules of FORWARD_CHAIN, as iptables (or with ipv6, ip6tables)
    argument lists.

    internet_overrides: {mac: True/False} for clients whose internet access
    differs from cfg.client_internet. Matched by MAC address, or with marks_on,
    the Wi-Fi interface, by the marks of tcx.InternetMarks."""
    ap = cfg.interface
    reject = ["-j", "REJECT", "--reject-with",
              "icmp6-port-unreachable" if ipv6 else "icmp-port-unreachable"]
    private = PRIVATE_NETWORKS6 if ipv6 else PRIVATE_NETWORKS
    rules = [
        # Replies, both ways: to the clients, and from them to the LAN
        ["-i", upstream, "-o", ap, "-m", "conntrack", "--ctstate", "RELATED,ESTABLISHED", "-j", "ACCEPT"],
        ["-i", ap, "-o", upstream, "-m", "conntrack", "--ctstate", "RELATED,ESTABLISHED", "-j", "ACCEPT"],
    ]
    # The LAN may always reach the clients, e.g. to open a device's web page:
    # client_lan is about the clients reaching the LAN. In router mode, this
    # needs a route to their network on the LAN's router.
    for net in private:
        rules.append(["-i", upstream, "-o", ap, "-s", net, "-j", "ACCEPT"])
    rules.append(["-i", upstream, "-o", ap, "-j", "DROP"])
    # The clients reaching the LAN
    for net in private:
        rules.append(["-i", ap, "-o", upstream, "-d", net] + (["-j", "ACCEPT"] if cfg.client_lan else reject))
    # The internet: per client, then the default
    if marks_on:
        own_internet = [(["-m", "mark", "--mark", f"{mark:#x}"], allowed)
                        for mark, allowed in ((MARK_WIFI_ALLOWED, True), (MARK_WIFI_DENIED, False))
                        if allowed in internet_overrides.values()]
    else:
        own_internet = [(["-m", "mac", "--mac-source", mac], allowed)
                        for mac, allowed in sorted(internet_overrides.items())]
    for match, allowed in own_internet:
        rules.append(["-i", ap, "-o", upstream, *match] + (["-j", "ACCEPT"] if allowed else reject))
    rules.append(["-i", ap, "-o", upstream] + (["-j", "ACCEPT"] if cfg.client_internet else reject))
    return rules


def bridged_rules(cfg, upstream, internet_overrides, ipv6=False, marks_on=None):
    """The rules of FORWARD_CHAIN in l2_bridge mode, where iptables sees what
    the bridge forwards (br_netfilter): matched by the bridge's ports, or with
    marks_on, the bridge's name, by the marks of tcx.py. Also needed to allow it
    all, as Docker's policy is to drop it."""
    def bridged(port_in, port_out):
        return ["-m", "physdev", "--physdev-is-bridged", "--physdev-in", port_in,
                "--physdev-out", port_out]

    def marked(mark):
        return ["-i", marks_on, "-o", marks_on, "-m", "mark", "--mark", mark]
    if marks_on:
        to_lan, to_wifi = marked(MARK_WIFI_ANY), marked(f"{MARK_LAN:#x}")
        own_internet = [(marked(f"{MARK_WIFI_ALLOWED:#x}"), True),
                        (marked(f"{MARK_WIFI_DENIED:#x}"), False)]
    else:
        to_lan, to_wifi = bridged(cfg.interface, upstream), bridged(upstream, cfg.interface)
        own_internet = [([*to_lan, "-m", "mac", "--mac-source", mac], allowed)
                        for mac, allowed in sorted(internet_overrides.items())]
    reject = ["-j", "DROP"]
    # What the clients need to get on the network and find names: DHCP and
    # DNS, and for IPv6 also neighbour and router discovery
    rules = [
        [*to_wifi, "-j", "ACCEPT"],
        [*to_lan, "-m", "conntrack", "--ctstate", "RELATED,ESTABLISHED", "-j", "ACCEPT"],
        [*to_lan, "-p", "udp", "--dport", "547" if ipv6 else "67", "-j", "ACCEPT"],
    ]
    if ipv6:
        rules += [[*to_lan, "-p", "ipv6-icmp", "--icmpv6-type", kind, "-j", "ACCEPT"]
                  for kind in ("133", "135", "136", "143")]
    networks = BRIDGED_NETWORKS6 if ipv6 else BRIDGED_NETWORKS
    for net in PRIVATE_NETWORKS6 + ("fe80::/10",) if ipv6 else PRIVATE_NETWORKS:
        rules += [[*to_lan, "-d", net, "-p", proto, "--dport", "53", "-j", "ACCEPT"]
                  for proto in ("udp", "tcp")]
    for net in networks:
        rules.append([*to_lan, "-d", net] + (["-j", "ACCEPT"] if cfg.client_lan else reject))
    for match, allowed in own_internet:
        rules.append(match + (["-j", "ACCEPT"] if allowed else reject))
    rules.append([*to_lan] + (["-j", "ACCEPT"] if cfg.client_internet else reject))
    return rules


def is_own_internet(rule):
    """Whether the rule is for the devices' own internet setting."""
    return "--mac-source" in rule or \
        bool({f"{MARK_WIFI_ALLOWED:#x}", f"{MARK_WIFI_DENIED:#x}"} & set(rule))


def devices_of(rules, internet_overrides):
    """The devices whose own internet setting these rules are for."""
    devices = set()
    for rule in rules:
        if "--mac-source" in rule:
            devices.add(rule[rule.index("--mac-source") + 1])
        for mark, allowed in ((MARK_WIFI_ALLOWED, True), (MARK_WIFI_DENIED, False)):
            if f"{mark:#x}" in rule:
                devices |= {mac for mac, a in internet_overrides.items() if a == allowed}
    return devices


def nat_rules(cfg, upstream, ipv6=False):
    """The rules of NAT_CHAIN: the clients' traffic leaves with the host's
    address. None in the bridge modes: the clients have LAN addresses. For IPv6,
    only from a unique local prefix: a global one is routed as it is."""
    if cfg.mode != "router":
        return []
    if ipv6:
        if not cfg.ipv6_prefix.subnet_of(ipaddress.IPv6Network(PRIVATE_NETWORKS6[0])):
            return []
        return [["-s", str(cfg.ipv6_prefix), "-o", upstream, "-j", "MASQUERADE"]]
    return [["-s", str(cfg.network), "-o", upstream, "-j", "MASQUERADE"]]


class Firewall:
    def __init__(self, iptables="iptables", run=None, ipv6=False):
        self.iptables = iptables
        self.ipv6 = ipv6
        # Whether the kernel can answer that something is blocked: see probe
        self.reject = True
        self._run = run or self._subprocess

    @staticmethod
    def _subprocess(args):
        return subprocess.run(args, capture_output=True, text=True).returncode == 0

    def _ipt(self, *args, check=True):
        ok = self._run([self.iptables, "-w", *args])
        if not ok and check:
            log.warning(f"iptables {' '.join(args)} failed")
        return ok

    def _chain(self, table, chain, parent, rules):
        """Create or flush chain, fill it, and jump to it from the top of
        parent. Returns the rules that failed."""
        if not self._ipt("-t", table, "-N", chain, check=False):
            self._ipt("-t", table, "-F", chain)
        failed = [rule for rule in rules if not self._ipt("-t", table, "-A", chain, *rule)]
        if not self._ipt("-t", table, "-C", parent, "-j", chain, check=False) and \
                not self._ipt("-t", table, "-I", parent, "1", "-j", chain) and rules:
            failed.append(["-j", chain])
        return failed

    def _supports(self, *rule):
        """Whether the kernel takes this rule, tried in a chain of its own."""
        self._ipt("-t", "filter", "-N", TEST_CHAIN, check=False)
        ok = self._ipt("-t", "filter", "-A", TEST_CHAIN, *rule, check=False)
        self._ipt("-t", "filter", "-F", TEST_CHAIN, check=False)
        self._ipt("-t", "filter", "-X", TEST_CHAIN, check=False)
        return ok

    def probe(self):
        """What Home Assistant OS's kernel for PCs has no modules for: matching
        MAC addresses, which it returns, and REJECT, replaced by DROP."""
        if not self._supports("-j", "REJECT"):
            self.reject = False
            log.info(f"{self.iptables}: no REJECT on this host, what is blocked gets no answer")
        return self._supports("-m", "mac", "--mac-source", "02:00:00:00:00:01", "-j", "RETURN")

    def apply(self, cfg, upstream, internet_overrides, marks_on=None):
        """marks_on: see bridged_rules and forward_rules. Returns the rules
        that failed."""
        rules = (bridged_rules if cfg.mode == "l2_bridge" else forward_rules)(
            cfg, upstream, internet_overrides, self.ipv6, marks_on)
        if not self.reject:
            rules = [rule[:rule.index("REJECT")] + ["DROP"] if "REJECT" in rule else rule
                     for rule in rules]
        return self._chain("filter", FORWARD_CHAIN, "FORWARD", rules) \
            + self._chain("nat", NAT_CHAIN, "POSTROUTING", nat_rules(cfg, upstream, self.ipv6))

    def remove(self):
        for table, chain, parent in (("filter", FORWARD_CHAIN, "FORWARD"),
                                     ("nat", NAT_CHAIN, "POSTROUTING")):
            while self._ipt("-t", table, "-D", parent, "-j", chain, check=False):
                pass
            self._ipt("-t", table, "-F", chain, check=False)
            self._ipt("-t", table, "-X", chain, check=False)


def detect_iptables(run=None):
    """iptables-nft or iptables-legacy: the one the host (Docker) uses."""
    run = run or (lambda args: subprocess.run(args, capture_output=True, text=True))
    for command in ("iptables-nft", "iptables-legacy"):
        try:
            result = run([command, "-w", "-S", "FORWARD"])
        except FileNotFoundError:
            continue
        if result.returncode == 0 and "DOCKER" in result.stdout:
            return command
    return "iptables-nft"


def ip6tables(iptables):
    """The ip6tables of the same backend as iptables, e.g. ip6tables-nft."""
    return iptables.replace("iptables", "ip6tables", 1)
