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
import netsetup
from clients import ClientStore, normalize_mac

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
        }
        self.store = ClientStore(f"{data_dir}/clients.json")
        self.on_change = on_change or (lambda: None)
        self.lock = threading.RLock()
        self.stopping = threading.Event()
        self.firewall = None
        self.upstream = None
        self.hostapd = None
        self.dnsmasq = None
        self.ctrl = hostapd.HostapdControl(f"{self.paths['ctrl_dir']}/{cfg.interface}")
        self.started_at = None
        self.error = None
        # Bridge mode: {interface: proxy_arp value before}
        self._proxy_arp = {}
        self._stations = {}
        self._leases = {}
        self._polled = 0.0

    # Setup

    def start(self):
        cfg = self.cfg
        os.makedirs(self.run_dir, exist_ok=True)
        netsetup.check_interface(cfg.interface)
        host_addresses = netsetup.addresses()
        self.upstream = cfg.upstream_interface or netsetup.default_route_interface()
        if cfg.mode == "bridge":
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

        netsetup.unblock_wifi()
        netsetup.set_managed(cfg.interface, False)
        netsetup.wait_unmanaged(cfg.interface)
        netsetup.setup_address(cfg)
        netsetup.enable_forwarding()

        self._write_deny_file()
        self._write_hosts_file()
        if self.upstream:
            self.firewall = firewall.Firewall(firewall.detect_iptables())
            log.info(f"Clients: internet {'allowed' if cfg.client_internet else 'blocked'}, "
                     f"LAN {'allowed' if cfg.client_lan else 'blocked'} "
                     f"(using {self.firewall.iptables})")
            self._apply_firewall()

        self._write(self.paths["dnsmasq_conf"],
                    dnsmasq.dnsmasq_conf(cfg, self.paths["leases"], self.paths["hosts"],
                                         self.upstream))
        self.dnsmasq = Process("dnsmasq", ["dnsmasq", "--keep-in-foreground",
                                           f"--conf-file={self.paths['dnsmasq_conf']}"])
        self.dnsmasq.start()

        self._write(self.paths["hostapd_conf"],
                    hostapd.hostapd_conf(cfg, self.paths["ctrl_dir"], self.paths["deny"]))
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
                netsetup.setup_address(cfg)

        if cfg.mode == "bridge":
            for iface in (self.upstream, cfg.interface):
                self._proxy_arp[iface] = netsetup.set_proxy_arp(iface, 1)
            netsetup.add_pool_routes(cfg)

        threading.Thread(target=self.ctrl.listen, args=(self._event, self.stopping),
                         daemon=True).start()
        self.started_at = time.time()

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
        if self.firewall:
            self.firewall.remove()
        for iface, old in self._proxy_arp.items():
            netsetup.restore_proxy_arp(iface, old)
        # The interface stays unmanaged by NetworkManager until the next
        # reboot: handing it back makes NetworkManager scan on it, which
        # keeps hostapd from starting right after (e.g. on a restart).
        netsetup.teardown_address(self.cfg.interface)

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
        if self.firewall:
            self.firewall.apply(self.cfg, self.upstream,
                                self.store.internet_overrides(self.cfg.client_internet))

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
        if self.cfg.mode == "bridge" and not self.stopping.is_set():
            # The routes are gone when hostapd restarts the interface
            netsetup.add_pool_routes(self.cfg)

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
        try:
            with open(self.paths["leases"]) as f:
                leases = dnsmasq.parse_leases(f.read())
        except OSError:
            leases = {}
        with self.lock:
            self._stations, self._leases = stations, leases
            self._polled = time.monotonic()
            self.store.seen(stations, leases)

    def clients(self):
        with self.lock:
            return self.store.merged(self._stations, self._leases)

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
                "mode": cfg.mode, "address": str(cfg.address), "network": str(cfg.network),
                "gateway": str(cfg.gateway) if cfg.gateway else None,
                "dhcp_range": [str(cfg.dhcp_start), str(cfg.dhcp_end)],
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
        with self.lock:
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
            if "internet" in changed:
                self._apply_firewall()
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
