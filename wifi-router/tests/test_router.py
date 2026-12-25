"""Tests of the parts that don't need a Wi-Fi adapter. Run: python3 -m unittest discover tests"""

import ipaddress
import json
import os
import struct
import sys
import tempfile
import unittest
import unittest.mock
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source"))

import config  # noqa: E402
import dnsmasq  # noqa: E402
import firewall  # noqa: E402
import hostapd  # noqa: E402
import mqtt_ha  # noqa: E402
import netsetup  # noqa: E402
import web  # noqa: E402
import clients  # noqa: E402
from clients import ClientStore  # noqa: E402
from config import ConfigError  # noqa: E402

BASE = {"interface": "wlan0", "ssid": "IoT", "passphrase": "secret123"}


def cfg(**options):
    return config.parse({**BASE, **options})


class TestConfig(unittest.TestCase):
    def test_defaults(self):
        c = cfg()
        self.assertEqual(c.address, ipaddress.IPv4Interface("192.168.50.1/24"))
        self.assertEqual((str(c.dhcp_start), str(c.dhcp_end)), ("192.168.50.100", "192.168.50.200"))
        self.assertEqual(c.channel, 6)
        self.assertFalse(c.client_internet)

    def test_dhcp_range_follows_address(self):
        c = cfg(address="11.0.0.1")
        self.assertEqual((str(c.dhcp_start), str(c.dhcp_end)), ("11.0.0.100", "11.0.0.200"))
        c = cfg(address="10.1.1.150")
        self.assertEqual(str(c.dhcp_start), "10.1.1.151")
        c = cfg(address="10.1.1.1", netmask="255.255.255.240")
        self.assertEqual((str(c.dhcp_start), str(c.dhcp_end)), ("10.1.1.8", "10.1.1.14"))

    def test_quoted_address(self):
        # Issue #29: an address that came quoted
        self.assertEqual(str(cfg(address="'192.168.2.1'").gateway), "192.168.2.1")

    def test_invalid(self):
        for options, message in [
            ({"passphrase": "short"}, "passphrase"),
            ({"ssid": ""}, "ssid"),
            ({"address": "192.168.1.300"}, "address"),
            ({"address": "192.168.50.0"}, "network's own address"),
            ({"netmask": "255.0.255.0"}, "netmask"),
            ({"channel": 40}, "channel"),
            ({"band": "5", "channel": 6}, "channel"),
            ({"country": "NLD"}, "country"),
            ({"dhcp_start": "192.168.50.1"}, "includes the address"),
            ({"dhcp_start": "192.168.51.10"}, "dhcp_start"),
            ({"hostapd_options": ["a=1\nb=2"]}, "one line"),
            ({"interface": "wlan0; reboot"}, "interface"),
        ]:
            with self.subTest(options=options), self.assertRaisesRegex(ConfigError, message):
                cfg(**options)

    def test_hex_psk(self):
        self.assertEqual(len(cfg(passphrase="a" * 64).passphrase), 64)


class TestHostapd(unittest.TestCase):
    def test_conf(self):
        text = hostapd.hostapd_conf(cfg(country="nl", hide_ssid=True, hostapd_options=["wmm_enabled=0"]),
                                    "/run/hostapd", "/data/blocked.txt")
        lines = text.splitlines()
        for line in ("interface=wlan0", "ssid=IoT", "wpa_passphrase=secret123", "channel=6",
                     "hw_mode=g", "country_code=NL", "ignore_broadcast_ssid=1",
                     "deny_mac_file=/data/blocked.txt", "ctrl_interface=/run/hostapd"):
            self.assertIn(line, lines)
        # The user's options come last, so they win
        self.assertEqual(lines[-1], "wmm_enabled=0")

    def test_5ghz(self):
        text = hostapd.hostapd_conf(cfg(band="5", channel=0), "/c", "/d")
        self.assertIn("hw_mode=a", text)
        self.assertIn("channel=36", text)

    def test_parse_sta(self):
        reply = ("aa:BB:cc:00:11:22\nflags=[AUTH][ASSOC][AUTHORIZED]\nrx_bytes=1000\ntx_bytes=2000\n"
                 "signal=-61\nconnected_time=42\n")
        mac, info = hostapd.parse_sta(reply)
        self.assertEqual(mac, "aa:bb:cc:00:11:22")
        sta = hostapd.station(info)
        self.assertEqual((sta["signal"], sta["rx_bytes"], sta["connected_time"], sta["authorized"]),
                         (-61, 1000, 42, True))
        self.assertIsNone(hostapd.station({})["signal"])
        self.assertIsNone(hostapd.station({"signal": "0"})["signal"])
        self.assertEqual(hostapd.parse_sta(""), (None, {}))
        self.assertEqual(hostapd.parse_sta("FAIL\n"), (None, {}))


class TestDnsmasq(unittest.TestCase):
    def test_conf(self):
        text = dnsmasq.dnsmasq_conf(cfg(address="11.0.0.1"), "/data/leases", "/data/hosts")
        self.assertIn("dhcp-range=11.0.0.100,11.0.0.200,255.255.255.0,24h", text)
        self.assertIn("dhcp-option=option:router,11.0.0.1", text)
        self.assertIn("dhcp-option=option:dns-server,11.0.0.1", text)
        self.assertIn("listen-address=11.0.0.1", text)
        text = dnsmasq.dnsmasq_conf(cfg(dns_servers=["1.1.1.1", "9.9.9.9"]), "/l", "/h")
        self.assertIn("dhcp-option=option:dns-server,1.1.1.1,9.9.9.9", text)

    def test_hosts_file(self):
        text = dnsmasq.hosts_file({
            "aa:00:00:00:00:01": {"name": "Kitchen Lamp!", "reserved_ip": "11.0.0.10"},
            "aa:00:00:00:00:02": {"name": "", "reserved_ip": "11.0.0.11"},
            "aa:00:00:00:00:03": {"name": "Only a name"},
            "aa:00:00:00:00:04": {"blocked": True},
        })
        self.assertEqual(text.splitlines(), [
            "aa:00:00:00:00:01,11.0.0.10,kitchen-lamp",
            "aa:00:00:00:00:02,11.0.0.11",
            "aa:00:00:00:00:03,only-a-name",
        ])

    def test_parse_leases(self):
        leases = dnsmasq.parse_leases(
            "1796610000 AA:bb:cc:dd:ee:01 11.0.0.101 lamp 01:aa:bb\n"
            "0 aa:bb:cc:dd:ee:02 11.0.0.102 * *\n"
            "duid 00:01:00:01\n")
        self.assertEqual(leases["aa:bb:cc:dd:ee:01"], {"ip": "11.0.0.101", "hostname": "lamp", "expiry": 1796610000})
        self.assertEqual(leases["aa:bb:cc:dd:ee:02"]["hostname"], "")
        self.assertEqual(len(leases), 2)


class TestFirewall(unittest.TestCase):
    def test_no_internet_no_lan(self):
        rules = firewall.forward_rules(cfg(), "end0", {})
        self.assertEqual(rules[0][:4], ["-i", "end0", "-o", "wlan0"])
        self.assertIn("RELATED,ESTABLISHED", rules[0])
        # Their replies to the LAN, which they can't reach on their own
        self.assertEqual(rules[1][:4], ["-i", "wlan0", "-o", "end0"])
        self.assertIn("RELATED,ESTABLISHED", rules[1])
        # The LAN can reach the clients, but not the internet
        inbound = [r for r in rules[2:] if r[:4] == ["-i", "end0", "-o", "wlan0"]]
        self.assertEqual([r[5] for r in inbound[:-1]], list(firewall.PRIVATE_NETWORKS))
        self.assertTrue(all(r[-1] == "ACCEPT" for r in inbound[:-1]))
        self.assertEqual(inbound[-1], ["-i", "end0", "-o", "wlan0", "-j", "DROP"])
        # The clients can't reach the LAN or the internet
        outbound = rules[2 + len(inbound):]
        self.assertTrue(outbound and all(r[:4] == ["-i", "wlan0", "-o", "end0"] and "REJECT" in r
                                         for r in outbound))
        self.assertEqual(rules[-1][:4], ["-i", "wlan0", "-o", "end0"])
        # Only traffic to the upstream is filtered: the host and Docker's networks are left alone
        self.assertTrue(all("end0" in r for r in rules))

    def test_internet_and_overrides(self):
        rules = firewall.forward_rules(cfg(client_internet=True), "end0",
                                       {"aa:00:00:00:00:01": False})
        lan = [r for r in rules if "-d" in r]
        self.assertTrue(lan and all("REJECT" in r for r in lan))
        per_client = [r for r in rules if "--mac-source" in r]
        self.assertEqual(per_client, [["-i", "wlan0", "-o", "end0", "-m", "mac", "--mac-source",
                                       "aa:00:00:00:00:01", "-j", "REJECT", "--reject-with",
                                       "icmp-port-unreachable"]])
        self.assertEqual(rules[-1][-1], "ACCEPT")
        # The LAN rules come before the per-client ones, which come before the default
        self.assertLess(rules.index(lan[-1]), rules.index(per_client[0]))

    def test_lan(self):
        rules = firewall.forward_rules(cfg(client_lan=True), "end0", {})
        self.assertIn(["-i", "end0", "-o", "wlan0", "-s", "10.0.0.0/8", "-j", "ACCEPT"], rules)
        self.assertTrue(all(r[-1] == "ACCEPT" for r in rules if "-d" in r))

    def test_apply_and_remove(self):
        calls = []
        existing = set()

        def run(args):
            calls.append(args[2:])
            op = args[4] if args[2] == "-t" else args[2]
            if op == "-N":
                return args[5] not in existing
            if op == "-C":
                return False
            return True
        fw = firewall.Firewall("iptables-nft", run)
        fw.apply(cfg(), "end0", {})
        self.assertIn(["-t", "filter", "-I", "FORWARD", "1", "-j", firewall.FORWARD_CHAIN], calls)
        self.assertIn(["-t", "nat", "-A", firewall.NAT_CHAIN, "-s", "192.168.50.0/24", "-o", "end0",
                       "-j", "MASQUERADE"], calls)
        calls.clear()
        deleted = []

        def run_remove(args):
            calls.append(args[2:])
            if args[4] == "-D":
                deleted.append(args)
                return len(deleted) <= 1  # one jump to delete per chain
            return True
        firewall.Firewall("iptables-nft", run_remove).remove()
        self.assertIn(["-t", "filter", "-X", firewall.FORWARD_CHAIN], calls)

    def test_detect(self):
        class R:
            def __init__(self, code, out):
                self.returncode, self.stdout = code, out
        self.assertEqual(firewall.detect_iptables(
            lambda a: R(0, "-A FORWARD -j DOCKER-USER") if a[0] == "iptables-legacy" else R(0, "")),
            "iptables-legacy")
        self.assertEqual(firewall.detect_iptables(lambda a: R(0, "-A FORWARD -j DOCKER-USER")), "iptables-nft")


class TestNetsetup(unittest.TestCase):
    def test_overlap(self):
        host = [("end0", ipaddress.IPv4Interface("192.168.2.10/24")),
                ("wlan0", ipaddress.IPv4Interface("192.168.50.1/24"))]
        netsetup.check_overlap(cfg(), host)  # its own interface doesn't count
        # Issue #22: the AP's network was the LAN's
        with self.assertRaisesRegex(ConfigError, "overlaps 192.168.2.0/24 of end0"):
            netsetup.check_overlap(cfg(address="192.168.2.1"), host)


class TestBridge(unittest.TestCase):
    LAN = ipaddress.IPv4Interface("10.0.0.5/24")
    GW = ipaddress.IPv4Address("10.0.0.1")

    def bridged(self, **options):
        c = cfg(mode="bridge", dhcp_start="10.0.0.230", dhcp_end="10.0.0.250", **options)
        config.bridge_to(c, self.LAN, self.GW)
        return c

    def test_config(self):
        c = self.bridged()
        self.assertEqual((c.address, c.gateway, str(c.network)), (self.LAN, self.GW, "10.0.0.0/24"))
        self.assertEqual([str(n) for n in c.pool],
                         ["10.0.0.230/31", "10.0.0.232/29", "10.0.0.240/29", "10.0.0.248/31",
                          "10.0.0.250/32"])

    def test_invalid(self):
        with self.assertRaisesRegex(ConfigError, "needs dhcp_start"):
            cfg(mode="bridge")
        for start, end, message in (("192.168.1.230", "192.168.1.250", "not a host address"),
                                    ("10.0.0.2", "10.0.0.9", "Home Assistant's address"),
                                    ("10.0.0.1", "10.0.0.4", "router")):
            c = cfg(mode="bridge", dhcp_start=start, dhcp_end=end)
            with self.assertRaisesRegex(ConfigError, message):
                config.bridge_to(c, self.LAN, self.GW)
        with self.assertRaisesRegex(ConfigError, "no default gateway"):
            config.bridge_to(cfg(mode="bridge", dhcp_start="10.0.0.230", dhcp_end="10.0.0.250"),
                             self.LAN, None)

    def test_dnsmasq(self):
        conf = dnsmasq.dnsmasq_conf(self.bridged(), "/data/l", "/data/h", "end0").splitlines()
        for line in ("port=0", "except-interface=end0",
                     "dhcp-range=10.0.0.230,10.0.0.250,255.255.255.0,24h",
                     "dhcp-option=option:router,10.0.0.1", "dhcp-option=option:dns-server,10.0.0.1"):
            self.assertIn(line, conf)
        self.assertFalse([line for line in conf if line.startswith(("listen-address", "domain="))])

    def test_firewall(self):
        c = self.bridged(client_internet=True, client_lan=True)
        self.assertEqual(firewall.nat_rules(c, "end0"), [])
        self.assertIn(["-i", "wlan0", "-o", "end0", "-j", "ACCEPT"],
                      firewall.forward_rules(c, "end0", {}))

    def test_reserved_ip_in_range(self):
        with tempfile.TemporaryDirectory() as d:
            store = ClientStore(os.path.join(d, "clients.json"))
            c = self.bridged()
            store.update("aa:bb:cc:dd:ee:ff", {"reserved_ip": "10.0.0.240"}, c)
            with self.assertRaisesRegex(ValueError, "not in the DHCP range"):
                store.update("aa:bb:cc:dd:ee:ff", {"reserved_ip": "10.0.0.20"}, c)

    def test_gateway_and_address(self):
        routes = [{"dst": "default", "gateway": "10.0.0.1", "dev": "end0", "metric": 100}]
        with unittest.mock.patch.object(netsetup, "_default_routes", return_value=routes):
            self.assertEqual(netsetup.default_gateway("end0"), self.GW)
            self.assertIsNone(netsetup.default_gateway("wlan0"))
        self.assertEqual(netsetup.interface_address("end0", [("wlan0", None), ("end0", self.LAN)]),
                         self.LAN)


class TestIPv6(unittest.TestCase):
    """Issue #45."""

    def v6(self, **options):
        c = cfg(address="11.0.0.1", ipv6=True, **options)
        if c.ipv6_prefix is None:
            c.ipv6_prefix = ipaddress.IPv6Network("fd12:3456:789a::/64")
        return c

    def test_prefix(self):
        self.assertIsNone(cfg().ipv6_prefix)
        self.assertEqual(str(cfg(ipv6_prefix="2001:db8:1:2::5/64").ipv6_prefix), "2001:db8:1:2::/64")
        self.assertEqual(str(self.v6().address6), "fd12:3456:789a::1/64")
        for bad in ("2001:db8::/48", "fe80::/64", "nope", "10.0.0.0/24"):
            with self.subTest(bad=bad), self.assertRaisesRegex(ConfigError, "ipv6_prefix"):
                cfg(ipv6_prefix=bad)

    def test_ula_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "ula")
            net = config.ula_prefix(path)
            self.assertEqual(net.prefixlen, 64)
            self.assertTrue(str(net).startswith("fd"))
            self.assertEqual(config.ula_prefix(path), net)

    def test_dnsmasq(self):
        conf = dnsmasq.dnsmasq_conf(self.v6(), "/data/l", "/data/h", "end0").splitlines()
        self.assertIn("listen-address=fd12:3456:789a::1", conf)
        self.assertIn("enable-ra", conf)
        self.assertIn("dhcp-range=fd12:3456:789a::1000,fd12:3456:789a::ffff,slaac,64,24h", conf)
        # No IPv6 internet: no default route for the clients
        self.assertIn("ra-param=wlan0,60,0", conf)
        conf = dnsmasq.dnsmasq_conf(self.v6(), "/data/l", "/data/h", "end0", ipv6_internet=True)
        self.assertIn("ra-param=wlan0,60\n", conf)
        self.assertNotIn("enable-ra", dnsmasq.dnsmasq_conf(cfg(), "/data/l", "/data/h", "end0"))

    def test_firewall(self):
        c = self.v6(client_internet=False, client_lan=True)
        rules = firewall.forward_rules(c, "end0", {"aa:00:00:00:00:01": True}, ipv6=True)
        flat = [" ".join(r) for r in rules]
        self.assertIn("-i wlan0 -o end0 -d fc00::/7 -j ACCEPT", flat)
        self.assertIn("-i end0 -o wlan0 -j DROP", flat)
        self.assertEqual(flat[-1], "-i wlan0 -o end0 -j REJECT --reject-with icmp6-port-unreachable")
        self.assertFalse(any("192.168" in r or "icmp-port" in r for r in flat))
        self.assertEqual(firewall.nat_rules(c, "end0", ipv6=True),
                         [["-s", "fd12:3456:789a::/64", "-o", "end0", "-j", "MASQUERADE"]])
        # A routed prefix goes out as it is
        self.assertEqual(firewall.nat_rules(self.v6(ipv6_prefix="2001:db8:1:2::/64"), "end0",
                                            ipv6=True), [])
        self.assertEqual(firewall.ip6tables("iptables-nft"), "ip6tables-nft")
        calls = []
        fw = firewall.Firewall("ip6tables-nft", run=lambda a: calls.append(a) or True, ipv6=True)
        fw.apply(c, "end0", {})
        self.assertTrue(all(a[0] == "ip6tables-nft" for a in calls))

    def test_link_local(self):
        self.assertEqual(str(netsetup.link_local("d8:3a:dd:d5:16:f9")), "fe80::da3a:ddff:fed5:16f9/64")

    def test_neighbours6(self):
        out = json.dumps([
            {"dst": "fd12:3456:789a::1:2", "lladdr": "AA:00:00:00:00:01", "state": ["REACHABLE"]},
            {"dst": "fe80::1", "lladdr": "aa:00:00:00:00:01", "state": ["STALE"]},
            {"dst": "fd12:3456:789a::99", "state": ["FAILED"]}])
        with unittest.mock.patch.object(netsetup, "run",
                                        return_value=unittest.mock.Mock(stdout=out)):
            self.assertEqual(netsetup.neighbours6("wlan0"),
                             {"aa:00:00:00:00:01": ["fd12:3456:789a::1:2"]})


class TestProxyArp(unittest.TestCase):
    """Issue #47: /proc/sys is read-only in the container, so proxy ARP goes
    through netlink."""

    def test_falls_back_to_netlink(self):
        def fake_open(path, mode="r"):
            if "w" in mode:
                raise OSError(30, "Read-only file system")
            return unittest.mock.mock_open(read_data="0\n")()

        calls = []
        with unittest.mock.patch("builtins.open", fake_open), \
                unittest.mock.patch.object(netsetup, "set_devconf",
                                           lambda *args: calls.append(args)), \
                unittest.mock.patch.object(netsetup, "run"):
            self.assertEqual(netsetup.set_proxy_arp("end0", 1), 0)
            netsetup.restore_proxy_arp("end0", 0)
        self.assertEqual(calls, [("end0", netsetup.IPV4_DEVCONF_PROXY_ARP, 1),
                                 ("end0", netsetup.IPV4_DEVCONF_PROXY_ARP, 0)])

    def test_both_fail(self):
        def fail(*args):
            raise OSError(1, "Operation not permitted")

        with unittest.mock.patch("builtins.open", unittest.mock.mock_open(read_data="0")) as m, \
                unittest.mock.patch.object(netsetup, "set_devconf", fail):
            m.side_effect = [m.return_value, OSError(30, "Read-only file system")]
            with self.assertRaisesRegex(RuntimeError, "end0.*Read-only.*netlink.*not permitted"):
                netsetup.set_proxy_arp("end0", 1)

    def test_message(self):
        sent = []

        class FakeSocket:
            def __init__(self, *args):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *args):
                pass

            def settimeout(self, t):
                pass

            def sendto(self, data, addr):
                sent.append(data)

            def recv(self, size):
                return struct.pack("=IHHIIi", 36, 2, 0, 1, 0, 0) + sent[0][:16]

        with unittest.mock.patch.object(netsetup.socket, "socket", FakeSocket), \
                unittest.mock.patch.object(netsetup.socket, "if_nametoindex", return_value=7):
            netsetup.set_devconf("end0", netsetup.IPV4_DEVCONF_PROXY_ARP, 1)
        msg = sent[0]
        self.assertEqual(struct.unpack_from("=IHH", msg), (len(msg), 19, 0x5))
        self.assertEqual(struct.unpack_from("=i", msg, 20)[0], 7)
        # IFLA_AF_SPEC { AF_INET { IFLA_INET_CONF { PROXY_ARP: 1 } } }
        self.assertEqual(msg[32:], struct.pack("=HHHHHHHHI", 20, 26 | 0x8000, 16, 2, 12, 1,
                                                8, 3, 1))


class TestClients(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "clients.json")
        self.now = 1000.0
        self.store = ClientStore(self.path, clock=lambda: self.now)
        self.cfg = cfg(address="11.0.0.1")

    def tearDown(self):
        self.tmp.cleanup()

    def test_behind_extender(self):
        # Issue #46: the extender is a station, the devices behind it only
        # have a lease, and the kernel reaches them at the extender's MAC
        ext, lamp, plug, gone = ("aa:00:00:00:00:e1", "aa:00:00:00:00:01",
                                 "aa:00:00:00:00:02", "aa:00:00:00:00:03")
        stations = {ext: {"signal": -60}}
        leases = {ext: {"ip": "11.0.0.100", "hostname": "RE315"},
                  lamp: {"ip": "11.0.0.101", "hostname": "lamp"},
                  plug: {"ip": "11.0.0.102", "hostname": "plug"},
                  gone: {"ip": "11.0.0.103", "hostname": "gone"}}
        neighbours = {"11.0.0.100": {"lladdr": ext, "state": ["REACHABLE"]},
                      "11.0.0.101": {"lladdr": ext, "state": ["DELAY"]},
                      "11.0.0.102": {"lladdr": ext, "state": ["STALE"]},
                      "11.0.0.103": {"lladdr": None, "state": ["FAILED"]}}
        relayed, stale = clients.relayed_clients(stations, leases, neighbours)
        self.assertEqual(relayed, {lamp: ext})
        self.assertEqual(stale, ["11.0.0.102"])

        self.store.seen(stations, leases, relayed)
        rows = {c["mac"]: c for c in self.store.merged(stations, leases, relayed)}
        self.assertTrue(rows[lamp]["online"])
        self.assertEqual((rows[lamp]["via"], rows[lamp]["via_name"]), (ext, "RE315"))
        self.assertEqual(rows[lamp]["last_seen"], self.now)
        self.assertFalse(rows[plug]["online"])
        self.assertIsNone(rows[ext]["via"])

    def test_neighbours(self):
        out = json.dumps([{"dst": "11.0.0.101", "lladdr": "AA:00:00:00:00:E1", "state": ["STALE"]},
                          {"dst": "11.0.0.103", "state": ["FAILED"]}])
        with unittest.mock.patch.object(netsetup, "run",
                                        return_value=unittest.mock.Mock(stdout=out)):
            self.assertEqual(netsetup.neighbours("wlan0"), {
                "11.0.0.101": {"lladdr": "aa:00:00:00:00:e1", "state": ["STALE"]},
                "11.0.0.103": {"lladdr": None, "state": ["FAILED"]}})

    def test_update_and_persist(self):
        changed = self.store.update("AA-00-00-00-00-01", {"name": " Lamp ", "reserved_ip": "11.0.0.10",
                                                          "internet": "allow"}, self.cfg)
        self.assertEqual(sorted(changed), ["internet", "name", "reserved_ip"])
        again = ClientStore(self.path)
        self.assertEqual(again.get("aa:00:00:00:00:01")["name"], "Lamp")
        self.assertEqual(again.internet_overrides(False), {"aa:00:00:00:00:01": True})
        self.assertEqual(again.internet_overrides(True), {})

    def test_validation(self):
        mac = "aa:00:00:00:00:01"
        for changes in ({"reserved_ip": "11.0.1.10"}, {"reserved_ip": "11.0.0.1"},
                        {"reserved_ip": "nope"}, {"internet": "maybe"}, {"color": "red"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.store.update(mac, changes, self.cfg)
        self.store.update(mac, {"reserved_ip": "11.0.0.10"}, self.cfg)
        with self.assertRaisesRegex(ValueError, "already reserved"):
            self.store.update("aa:00:00:00:00:02", {"reserved_ip": "11.0.0.10"}, self.cfg)
        with self.assertRaises(ValueError):
            self.store.update("not-a-mac", {}, self.cfg)

    def test_merged(self):
        self.store.update("aa:00:00:00:00:01", {"name": "Lamp"}, self.cfg)
        stations = {"aa:00:00:00:00:02": {"signal": -50, "connected_time": 10}}
        leases = {"aa:00:00:00:00:02": {"ip": "11.0.0.102", "hostname": "esp-plug", "expiry": 0},
                  "aa:00:00:00:00:01": {"ip": "11.0.0.101", "hostname": "lamp-123", "expiry": 0}}
        self.store.seen(stations, leases)
        merged = self.store.merged(stations, leases)
        self.assertEqual([c["name"] for c in merged], ["esp-plug", "Lamp"])  # connected first
        plug, lamp = merged
        self.assertTrue(plug["online"])
        self.assertEqual((plug["ip"], plug["signal"], plug["last_seen"]), ("11.0.0.102", -50, 1000.0))
        self.assertEqual((lamp["custom_name"], lamp["hostname"], lamp["online"]), ("Lamp", "lamp-123", False))

    def test_seen_saves_only_news(self):
        self.store.seen({"aa:00:00:00:00:01": {}}, {})
        mtime = os.stat(self.path).st_mtime_ns
        os.utime(self.path, ns=(0, 0))
        self.now += 30
        self.store.seen({"aa:00:00:00:00:01": {}}, {})
        self.assertEqual(os.stat(self.path).st_mtime_ns, 0)
        self.assertNotEqual(mtime, 0)


class FakeRouter:
    def __init__(self):
        self.updates = []

    def state(self):
        return {"clients": [], "counts": {"online": 0}}

    def update_client(self, mac, changes):
        if "bad" in changes:
            raise ValueError("bad setting")
        self.updates.append((mac, changes))
        return list(changes)

    def kick(self, mac):
        return True

    def forget(self, mac):
        self.updates.append((mac, None))


class TestWeb(unittest.TestCase):
    def setUp(self):
        self.router = FakeRouter()
        self.server = web.serve(self.router, "127.0.0.1", 0, allowed_clients=("127.0.0.1",))
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def request(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as err:
            with err:
                return err.code, err.read()

    def test_pages_and_api(self):
        status, body = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn(b"<title>Wi-Fi Router</title>", body)
        self.assertEqual(self.request("GET", "/app.js")[0], 200)
        self.assertEqual(self.request("GET", "/../config.py")[0], 404)
        status, body = self.request("GET", "/api/state")
        self.assertEqual(json.loads(body)["counts"], {"online": 0})

    def test_client_actions(self):
        mac = "aa:00:00:00:00:01"
        status, body = self.request("POST", f"/api/clients/{mac}", {"name": "Lamp"})
        self.assertEqual((status, json.loads(body)), (200, {"changed": ["name"]}))
        self.assertEqual(self.request("POST", f"/api/clients/{mac}", {"bad": 1})[0], 400)
        self.assertEqual(self.request("POST", f"/api/clients/{mac}", ["list"])[0], 400)
        self.assertEqual(self.request("POST", f"/api/clients/{mac}/kick")[0], 200)
        self.assertEqual(self.request("DELETE", f"/api/clients/{mac}")[0], 200)
        self.assertEqual(self.request("POST", "/api/clients/nope")[0], 404)

    def test_only_ingress(self):
        self.server.RequestHandlerClass.allowed_clients = ("172.30.32.2",)
        self.assertEqual(self.request("GET", "/api/state")[0], 403)


class TestSupervisorApi(unittest.TestCase):
    def test_socket_without_token(self):
        import http.server
        import socketserver
        import threading
        seen = {}

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                seen["path"], seen["auth"] = self.path, self.headers.get("Authorization")
                body = json.dumps({"data": {"host": "core-mosquitto", "port": 1883}}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        class Server(socketserver.UnixStreamServer):
            def get_request(self):
                request, _ = super().get_request()
                return request, ("supervisor", 0)

        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "supervisor.sock")
            server = Server(path, Handler)
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                env = {"SUPERVISOR_SOCKET": path, "SUPERVISOR_TOKEN": "secret"}
                with unittest.mock.patch.dict(os.environ, env):
                    broker = mqtt_ha.supervisor_mqtt()
            finally:
                server.shutdown()
                server.server_close()
        self.assertEqual(broker["host"], "core-mosquitto")
        # The socket identifies the app: no token, and no TCP
        self.assertEqual(seen, {"path": "/services/mqtt", "auth": None})

    def test_no_api(self):
        with unittest.mock.patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(mqtt_ha.supervisor_mqtt())


if __name__ == "__main__":
    unittest.main()
