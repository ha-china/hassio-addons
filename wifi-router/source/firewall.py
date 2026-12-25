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
# Destinations taken as LAN rather than internet
PRIVATE_NETWORKS = ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "100.64.0.0/10",
                    "169.254.0.0/16")
# The same for IPv6: unique local addresses
PRIVATE_NETWORKS6 = ("fc00::/7",)


def forward_rules(cfg, upstream, internet_overrides, ipv6=False):
    """The rules of FORWARD_CHAIN, as iptables (or with ipv6, ip6tables)
    argument lists.

    internet_overrides: {mac: True/False} for clients whose internet access
    differs from cfg.client_internet."""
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
    for mac, allowed in sorted(internet_overrides.items()):
        rules.append(["-i", ap, "-o", upstream, "-m", "mac", "--mac-source", mac]
                     + (["-j", "ACCEPT"] if allowed else reject))
    rules.append(["-i", ap, "-o", upstream] + (["-j", "ACCEPT"] if cfg.client_internet else reject))
    return rules


def nat_rules(cfg, upstream, ipv6=False):
    """The rules of NAT_CHAIN: the clients' traffic leaves with the host's
    address. None in bridge mode: the clients have LAN addresses. For IPv6,
    only from a unique local prefix: a global one is routed as it is."""
    if cfg.mode == "bridge":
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
        """Create or flush chain, fill it, and jump to it from the top of parent."""
        if not self._ipt("-t", table, "-N", chain, check=False):
            self._ipt("-t", table, "-F", chain)
        for rule in rules:
            self._ipt("-t", table, "-A", chain, *rule)
        if not self._ipt("-t", table, "-C", parent, "-j", chain, check=False):
            self._ipt("-t", table, "-I", parent, "1", "-j", chain)

    def apply(self, cfg, upstream, internet_overrides):
        self._chain("filter", FORWARD_CHAIN, "FORWARD",
                    forward_rules(cfg, upstream, internet_overrides, self.ipv6))
        self._chain("nat", NAT_CHAIN, "POSTROUTING", nat_rules(cfg, upstream, self.ipv6))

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
