"""The access point: sets up the host, runs hostapd and dnsmasq, and applies
the clients' settings."""

import logging
import os
import signal
import subprocess
import threading
import time

import config
import dnsmasq
import firewall
import hostapd
import lanbridge
import netsetup
import snoop
import tcx
from clients import ClientStore, normalize_mac, relayed_clients

log = logging.getLogger(__name__)


class Process:
    """A daemon whose output goes to our log."""

    def __init__(self, name, args):
        self.name = name
        self.args = args
        self.proc = None
        self.started = 0.0
        self.failures = 0

    def start(self):
        self.proc = subprocess.Popen(self.args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     text=True, bufsize=1, errors="replace")
        self.started = time.monotonic()
        threading.Thread(target=self._log_output, args=(self.proc,), daemon=True).start()

    def _log_output(self, proc):
        for line in proc.stdout:
            line = line.rstrip()
            if line:
                log.info(f"{self.name}: {line}")

    def running(self):
        return self.proc is not None and self.proc.poll() is None

    def signal(self, sig):
        if self.running():
            self.proc.send_signal(sig)

    def stop(self, timeout=5):
        if not self.running():
            return
        self.proc.terminate()
        try:
            self.proc.wait(timeout)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()


class Router:
    def __init__(self, cfg, data_dir="/data", run_dir="/run/wifi-router", on_change=None):
        self.cfg = cfg
        self.run_dir = run_dir
        self.paths = {
            "hostapd_conf": f"{run_dir}/hostapd.conf",
            "dnsmasq_conf": f"{run_dir}/dnsmasq.conf",
            "ctrl_dir": "/run/hostapd",
            "deny": f"{data_dir}/blocked.txt",
            "hosts": f"{data_dir}/dhcp-hosts.txt",
            "leases": f"{data_dir}/dnsmasq.leases",
            "ula": f"{data_dir}/ipv6-prefix.txt",
        }
        self.store = ClientStore(f"{data_dir}/clients.json")
        self.on_change = on_change or (lambda: None)
        self.lock = threading.RLock()
        self.stopping = threading.Event()
        self.firewall = None
        self.firewall6 = None
        self.ipv6_internet = False
        self.upstream = None
        self.hostapd = None
        self.dnsmasq = None
        self.ctrl = hostapd.HostapdControl(f"{self.paths['ctrl_dir']}/{cfg.interface}")
        self.started_at = None
        self.error = None
        # The devices whose own internet setting couldn't be applied
        self._not_applied = set()
        # Marks for iptables, where it can't match MAC addresses
        self._marks = None
        # Bridge mode: {interface: proxy_arp value before}
        self._proxy_arp = {}
        # l2_bridge mode: the link to the LAN, and what is learnt of the
        # devices' addresses
        self._bridge = None
        self._snoop = None
        self._stations = {}
        self._leases = {}
        self._relayed = {}
        self._ipv6 = {}
        self._polled = 0.0

    # Setup

    def start(self):
        cfg = self.cfg
        os.makedirs(self.run_dir, exist_ok=True)
        netsetup.check_interface(cfg.interface)
        lanbridge.clean_up(cfg.interface)
        if cfg.mode == "l2_bridge":
            self._wait_for_lan()
        host_addresses = netsetup.addresses()
        self.upstream = cfg.upstream_interface or netsetup.default_route_interface()
        if cfg.mode == "l2_bridge":
            self._check_l2_bridge()
            log.info(f"Access point on {cfg.interface}: '{cfg.ssid}', channel {cfg.channel} "
                     f"({cfg.band} GHz), on the same network as {self.upstream}: the LAN's "
                     "DHCP server gives the devices their addresses")
        elif cfg.mode == "bridge":
            if not self.upstream:
                raise config.ConfigError("bridge mode: no upstream interface (no default route)")
            config.bridge_to(cfg, netsetup.interface_address(self.upstream, host_addresses),
                             netsetup.default_gateway(self.upstream))
            log.info(f"Access point on {cfg.interface}: '{cfg.ssid}', channel {cfg.channel} "
                     f"({cfg.band} GHz), bridged to the LAN {cfg.network} on {self.upstream}: "
                     f"clients get {cfg.dhcp_start} to {cfg.dhcp_end}, gateway {cfg.gateway}")
        else:
            netsetup.check_overlap(cfg, host_addresses)
            log.info(f"Access point on {cfg.interface}: '{cfg.ssid}', channel {cfg.channel} "
                     f"({cfg.band} GHz), network {cfg.address}, upstream {self.upstream or 'none'}")

        self._setup_ipv6()

        netsetup.unblock_wifi()
        netsetup.set_managed(cfg.interface, False)
        netsetup.wait_unmanaged(cfg.interface)
        if cfg.mode == "l2_bridge":
            netsetup.clear_address(cfg.interface)
            self._start_l2_bridge()
        else:
            netsetup.setup_address(cfg)
            netsetup.enable_forwarding()

        self._write_deny_file()
        self._write_hosts_file()
        if self.upstream:
            self.firewall = firewall.Firewall(firewall.detect_iptables())
            log.info(f"Clients: internet {'allowed' if cfg.client_internet else 'blocked'}, "
                     f"LAN {'allowed' if cfg.client_lan else 'blocked'} "
                     f"(using {self.firewall.iptables})")
            if cfg.ipv6 or cfg.mode == "l2_bridge":
                self.firewall6 = firewall.Firewall(firewall.ip6tables(self.firewall.iptables),
                                                   ipv6=True)
            matches_mac = [fw.probe() for fw in (self.firewall, self.firewall6) if fw]
            if cfg.mode != "l2_bridge" and not all(matches_mac):
                self._start_marks()
            failed = self._apply_firewall()
            if failed:
                log.error("Their internet setting could not be applied, they have the default "
                          f"access: {', '.join(sorted(failed))}")

        if cfg.mode != "l2_bridge":
            self._write(self.paths["dnsmasq_conf"],
                        dnsmasq.dnsmasq_conf(cfg, self.paths["leases"], self.paths["hosts"],
                                             self.upstream, self.ipv6_internet))
            self.dnsmasq = Process("dnsmasq", ["dnsmasq", "--keep-in-foreground",
                                               f"--conf-file={self.paths['dnsmasq_conf']}"])
            self.dnsmasq.start()

        self._write(self.paths["hostapd_conf"],
                    hostapd.hostapd_conf(cfg, self.paths["ctrl_dir"], self.paths["deny"],
                                         lanbridge.BRIDGE if cfg.mode == "l2_bridge" else None))
        self.hostapd = Process("hostapd", ["hostapd", self.paths["hostapd_conf"]])
        for attempt in range(1, 4):
            self.hostapd.start()
            try:
                self._wait_for_hostapd()
                break
            except RuntimeError as err:
                # e.g. "Could not connect to kernel driver" while the
                # interface is still being released
                if attempt == 3:
                    raise
                log.warning(f"{err}; retrying in 5 s")
                self.hostapd.stop()
                time.sleep(5)
                if cfg.mode != "l2_bridge":
                    netsetup.setup_address(cfg)

        netsetup.add_address6(cfg)
        if cfg.mode == "bridge":
            for iface in (self.upstream, cfg.interface):
                self._proxy_arp[iface] = netsetup.set_proxy_arp(iface, 1)
            netsetup.add_pool_routes(cfg)

        threading.Thread(target=self.ctrl.listen, args=(self._event, self.stopping),
                         daemon=True).start()
        self.started_at = time.time()

    def _start_marks(self):
        self._marks = tcx.InternetMarks(self.cfg.interface)
        try:
            self._marks.start()
            log.info("The devices' internet setting uses BPF: this host's iptables can't match "
                     "MAC addresses")
        except RuntimeError as err:
            self._marks.stop()
            self._marks = None
            log.warning("This host's iptables can't match MAC addresses, and marking the "
                        f"devices' traffic failed ({err}): no internet setting per device")

    # l2_bridge mode

    @staticmethod
    def _wait_for_lan(timeout=30):
        """The host's connection may still be coming up, e.g. at boot."""
        deadline = time.monotonic() + timeout
        while not netsetup.default_route_interface() and time.monotonic() < deadline:
            time.sleep(1)

    def _check_l2_bridge(self):
        cfg = self.cfg
        if not self.upstream:
            raise config.ConfigError("l2_bridge mode: no upstream interface (no default route)")
        lanbridge.check_upstream(self.upstream)
        restricted = not (cfg.client_internet and cfg.client_lan) or \
            self.store.internet_overrides(cfg.client_internet)
        if restricted and not (lanbridge.bridge_filtered() and lanbridge.bridge_filtered(True)):
            raise config.ConfigError(
                "l2_bridge mode: this host doesn't filter bridged traffic (br_netfilter), so "
                "client_internet, client_lan and the devices' internet setting can't block "
                "anything: allow them all, or use router mode")

    def _start_l2_bridge(self):
        cfg = self.cfg
        # For the page
        cfg.address = netsetup.interface_address(self.upstream, netsetup.addresses())
        cfg.lan_gateway = netsetup.default_gateway(self.upstream)
        self._bridge = lanbridge.LanBridge(self.upstream, cfg.interface)
        self._bridge.start()
        self._snoop = snoop.Snoop(lanbridge.BRIDGE)
        self._snoop.start(self.stopping)

    def _setup_ipv6(self):
        """Router mode: the clients' IPv6 network, the one in the options or
        a unique local one the app keeps. Turns cfg.ipv6 off where it can't work."""
        cfg = self.cfg
        if not cfg.ipv6:
            return
        if cfg.mode == "l2_bridge":
            log.info("ipv6: not needed in l2_bridge mode, the devices get the LAN's own IPv6")
            cfg.ipv6 = False
            return
        if cfg.mode == "bridge":
            log.warning("ipv6: only in router mode for now, the clients get IPv4 only")
            cfg.ipv6 = False
            return
        if not netsetup.ipv6_enabled(cfg.interface):
            log.warning(f"ipv6: IPv6 is disabled on {cfg.interface} on this host, "
                        "the clients get IPv4 only")
            cfg.ipv6 = False
            return
        if cfg.ipv6_prefix is None:
            cfg.ipv6_prefix = config.ula_prefix(self.paths["ula"])
        self.ipv6_internet = bool(self.upstream) and netsetup.ipv6_default_route(self.upstream)
        if self.ipv6_internet and not netsetup.ipv6_forwarding():
            log.warning("ipv6: IPv6 forwarding is off on this host: the clients reach "
                        "Home Assistant over IPv6, but not the LAN or the internet")
            self.ipv6_internet = False
        log.info(f"IPv6: clients on {cfg.ipv6_prefix}, "
                 + (f"internet through {self.upstream}" if self.ipv6_internet
                    else "no IPv6 internet (the host has no IPv6 default route)"))

    def _wait_for_hostapd(self, timeout=15):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if not self.hostapd.running():
                raise RuntimeError("hostapd stopped, see its messages above")
            if self.ctrl.ping():
                return
            time.sleep(0.5)
        raise RuntimeError("hostapd did not start within 15 s")

    def stop(self):
        self.stopping.set()
        for proc in (self.hostapd, self.dnsmasq):
            if proc:
                proc.stop()
        for fw in (self.firewall, self.firewall6):
            if fw:
                fw.remove()
        for iface, old in self._proxy_arp.items():
            netsetup.restore_proxy_arp(iface, old)
        # The interface stays unmanaged by NetworkManager until the next
        # reboot: handing it back makes NetworkManager scan on it, which
        # keeps hostapd from starting right after (e.g. on a restart).
        netsetup.teardown_address(self.cfg.interface)
        if self._marks:
            self._marks.stop()
        if self._bridge:
            self._bridge.stop()

    @staticmethod
    def _write(path, text):
        tmp = f"{path}.tmp"
        with open(tmp, "w") as f:
            f.write(text)
        os.replace(tmp, path)

    def _write_deny_file(self):
        self._write(self.paths["deny"], "".join(f"{mac}\n" for mac in self.store.blocked()))

    def _write_hosts_file(self):
        self._write(self.paths["hosts"], dnsmasq.hosts_file(self.store.clients))

    def _apply_firewall(self):
        """Returns the devices whose own internet setting couldn't be applied."""
        overrides = self.store.internet_overrides(self.cfg.client_internet)
        upstream, marks, marks_on = self.upstream, self._marks, self.cfg.interface
        if self.cfg.mode == "l2_bridge":
            # The bridge's port towards the LAN
            upstream, marks_on = lanbridge.PORT, lanbridge.BRIDGE
            marks = self._bridge.filters if self._bridge.filters.marks else None
        not_applied = set()
        if marks:
            try:
                marks.set_internet(overrides)
            except RuntimeError as err:
                log.warning(f"Marking the devices' traffic failed: {err}")
                not_applied = set(overrides)
        failed = [rule for fw in (self.firewall, self.firewall6) if fw
                  for rule in fw.apply(self.cfg, upstream, overrides, marks_on if marks else None)]
        others = [rule for rule in failed if not firewall.is_own_internet(rule)]
        self.error = ("Some firewall rules could not be applied, so the internet and LAN "
                      "settings may not work: see the app's log") if others else None
        self._not_applied = not_applied | firewall.devices_of(failed, overrides)
        return self._not_applied

    # Running

    def supervise(self):
        """Restart a daemon that stopped. Raises when one keeps failing."""
        for proc in (self.dnsmasq, self.hostapd):
            if proc and not proc.running() and not self.stopping.is_set():
                quick = time.monotonic() - proc.started < 60
                proc.failures = proc.failures + 1 if quick else 1
                if proc.failures > 5:
                    raise RuntimeError(f"{proc.name} keeps stopping, giving up")
                log.warning(f"{proc.name} stopped (exit code {proc.proc.returncode}), restarting")
                time.sleep(min(30, 2 ** proc.failures))
                proc.start()
        if not self.stopping.is_set():
            # The routes and IPv6 address are gone when hostapd restarts the interface
            if self.cfg.mode == "bridge":
                netsetup.add_pool_routes(self.cfg)
            netsetup.add_address6(self.cfg)

    def _event(self, event):
        kind, _, mac = event.partition(" ")
        if kind in ("AP-STA-CONNECTED", "AP-STA-DISCONNECTED"):
            mac = mac.split()[0].lower() if mac else ""
            name = self.store.get(mac)["name"] or self._leases.get(mac, {}).get("hostname") or mac
            log.info(f"{'Connected' if kind == 'AP-STA-CONNECTED' else 'Disconnected'}: {name}")
            self.poll()
            self.on_change()

    def poll(self):
        """Refresh the connected stations and the leases."""
        try:
            stations = self.ctrl.stations()
        except OSError as err:
            log.debug(f"hostapd control: {err}")
            stations = {}
        relayed = {}
        if self.cfg.mode == "l2_bridge":
            self._bridge.set_clients(stations)
            leases = self._snoop.leases({*stations, *self.store.clients})
        else:
            try:
                with open(self.paths["leases"]) as f:
                    leases = dnsmasq.parse_leases(f.read())
            except OSError:
                leases = {}
            relayed, stale = relayed_clients(stations, leases,
                                             netsetup.neighbours(self.cfg.interface))
            # Checked again by the kernel by the next poll
            netsetup.nudge(stale)
        ipv6 = netsetup.neighbours6(self.cfg.interface) if self.cfg.ipv6 else {}
        with self.lock:
            self._stations, self._leases, self._relayed = stations, leases, relayed
            self._ipv6 = ipv6
            self._polled = time.monotonic()
            self.store.seen(stations, leases, relayed)

    def clients(self):
        with self.lock:
            clients = self.store.merged(self._stations, self._leases, self._relayed, self._ipv6)
            return [{**c, "internet_applied": c["mac"] not in self._not_applied} for c in clients]

    def state(self):
        cfg = self.cfg
        if self.started_at and time.monotonic() - self._polled > 2:
            # Live connection times and traffic for the page, which asks every 5 s
            self.poll()
        clients = self.clients()
        return {
            "ap": {
                "ssid": cfg.ssid, "interface": cfg.interface, "band": cfg.band,
                "channel": cfg.channel, "country": cfg.country, "hidden": cfg.hide_ssid,
                "mode": cfg.mode,
                "address": str(cfg.address) if cfg.address else None,
                "network": str(cfg.network) if cfg.address else None,
                "ipv6_network": str(cfg.ipv6_prefix) if cfg.ipv6 else None,
                "ipv6_internet": self.ipv6_internet,
                "gateway": str(cfg.gateway) if cfg.gateway else None,
                "dhcp_range": [str(cfg.dhcp_start), str(cfg.dhcp_end)] if cfg.dhcp_start else None,
                "client_internet": cfg.client_internet, "client_lan": cfg.client_lan,
                "client_isolation": cfg.client_isolation, "upstream": self.upstream,
                "running": bool(self.hostapd and self.hostapd.running()),
                "started_at": self.started_at, "error": self.error,
            },
            "counts": {
                "online": sum(c["online"] for c in clients),
                "known": len(clients),
                "blocked": sum(c["blocked"] for c in clients),
            },
            "clients": clients,
            "now": time.time(),
        }

    # Actions from the UI

    def update_client(self, mac, changes):
        mac = normalize_mac(mac)
        if self.cfg.mode == "l2_bridge" and changes.get("internet", "default") != "default" \
                and not (lanbridge.bridge_filtered() and lanbridge.bridge_filtered(True)):
            raise ValueError("this host doesn't filter bridged traffic: no internet setting per device")
        with self.lock:
            old_internet = self.store.get(mac)["internet"]
            old_ip = self._leases.get(mac, {}).get("ip")
            changed = self.store.update(mac, changes, self.cfg)
            if "blocked" in changed:
                self._write_deny_file()
                if self.store.get(mac)["blocked"]:
                    self.ctrl.deny(mac)
                    log.info(f"Blocked {mac}")
                else:
                    self.ctrl.allow(mac)
                    log.info(f"Unblocked {mac}")
            if {"name", "reserved_ip"} & set(changed):
                self._write_hosts_file()
                if self.dnsmasq:
                    self.dnsmasq.signal(signal.SIGHUP)
                new_ip = self.store.get(mac)["reserved_ip"]
                if "reserved_ip" in changed and new_ip and new_ip != old_ip and mac in self._stations:
                    # Reconnecting makes it ask for an address again, and get the new one
                    log.info(f"Reconnecting {mac} to give it {new_ip}")
                    self.ctrl.deauthenticate(mac)
            if "internet" in changed and mac in self._apply_firewall():
                self.store.update(mac, {"internet": old_internet}, self.cfg)
                self._apply_firewall()
                raise ValueError("the internet setting could not be applied on this host, so it "
                                 "was not changed: see the app's log")
        self.on_change()
        return changed

    def kick(self, mac):
        mac = normalize_mac(mac)
        log.info(f"Disconnecting {mac}")
        return self.ctrl.deauthenticate(mac)

    def forget(self, mac):
        mac = normalize_mac(mac)
        with self.lock:
            was = self.store.get(mac)
            self.store.forget(mac)
            if was["blocked"]:
                self._write_deny_file()
                self.ctrl.allow(mac)
            if was["internet"] != "default":
                self._apply_firewall()
            self._write_hosts_file()
            if self.dnsmasq:
                self.dnsmasq.signal(signal.SIGHUP)
        self.on_change()
