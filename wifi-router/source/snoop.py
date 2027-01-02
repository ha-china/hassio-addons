"""l2_bridge mode: the devices' addresses and names. The LAN's DHCP server
gives them out, so the app learns them from the broadcasts on the bridge: ARP
(their address, also a fixed one) and DHCP requests (their host name)."""

import ctypes
import logging
import socket
import struct
import threading

log = logging.getLogger(__name__)

ETH_P_ALL = 3
ETH_P_ARP = 0x0806
SO_ATTACH_FILTER = 26
# tcpdump -dd "arp or (udp dst port 67 and not fragmented)": keeps the LAN's
# other traffic in the kernel
FILTER = [
    (0x28, 0, 0, 12),       # ldh [12], the EtherType
    (0x15, 8, 0, 0x0806),   # ARP: accept
    (0x15, 0, 8, 0x0800),   # not IPv4: drop
    (0x30, 0, 0, 23),       # ldb [23], the protocol
    (0x15, 0, 6, 17),       # not UDP: drop
    (0x28, 0, 0, 20),       # ldh [20], the fragment offset
    (0x45, 4, 0, 0x1fff),   # a later fragment: drop
    (0xb1, 0, 0, 14),       # x = the IP header's length
    (0x48, 0, 0, 16),       # ldh [x + 16], the destination port
    (0x15, 0, 1, 67),       # not 67: drop
    (0x06, 0, 0, 0x40000),  # accept
    (0x06, 0, 0, 0),        # drop
]
DHCP_MAGIC = b"\x63\x82\x53\x63"


def _mac(data):
    return ":".join(f"{b:02x}" for b in data)


def parse(frame):
    """(mac, {"ip": ..} or {"hostname": ..}) from an ARP or DHCP client
    frame, or None."""
    if len(frame) < 42:
        return None
    if struct.unpack_from("!H", frame, 12)[0] == ETH_P_ARP:
        if frame[14:20] != b"\x00\x01\x08\x00\x06\x04":
            return None
        ip = frame[28:32]
        # 0.0.0.0: a probe, before the device takes the address
        return (_mac(frame[22:28]), {"ip": socket.inet_ntoa(ip)}) if any(ip) else None
    dhcp = frame[14 + (frame[14] & 0xf) * 4 + 8:]
    if len(dhcp) < 240 or dhcp[0] != 1 or dhcp[1:3] != b"\x01\x06" or dhcp[236:240] != DHCP_MAGIC:
        return None
    options, i = {}, 240
    while i + 1 < len(dhcp) and dhcp[i] != 255:
        if dhcp[i] == 0:
            i += 1
            continue
        options[dhcp[i]] = dhcp[i + 2:i + 2 + dhcp[i + 1]]
        i += 2 + dhcp[i + 1]
    name = options.get(12, b"").rstrip(b"\0").decode(errors="replace")
    name = "".join(c for c in name if c.isprintable())[:64]
    return (_mac(dhcp[28:34]), {"hostname": name}) if name else None


class Snoop:
    """Keeps {mac: {ip, hostname, expiry}}, as dnsmasq.parse_leases returns."""

    # Any device of the LAN can send these: enough for a home
    MAX = 4096

    def __init__(self, interface):
        self.interface = interface
        self._seen = {}
        self._lock = threading.Lock()

    def start(self, stop):
        threading.Thread(target=self._run, args=(stop,), daemon=True).start()

    def _open(self):
        sock = socket.socket(socket.AF_PACKET, socket.SOCK_RAW)
        code = b"".join(struct.pack("=HBBI", *op) for op in FILTER)
        buf = ctypes.create_string_buffer(code, len(code))
        sock.setsockopt(socket.SOL_SOCKET, SO_ATTACH_FILTER,
                        struct.pack("@HP", len(FILTER), ctypes.addressof(buf)))
        sock.settimeout(5)
        sock.bind((self.interface, ETH_P_ALL))
        return sock

    def _run(self, stop):
        while not stop.is_set():
            try:
                with self._open() as sock:
                    while not stop.is_set():
                        try:
                            self.add(parse(sock.recv(2048)))
                        except TimeoutError:
                            pass
            except OSError as err:
                log.debug(f"snoop on {self.interface}: {err}")
                stop.wait(5)

    def add(self, found):
        if not found:
            return
        mac, info = found
        with self._lock:
            if mac not in self._seen and len(self._seen) >= self.MAX:
                self._seen.pop(next(iter(self._seen)))
            self._seen.setdefault(mac, {"ip": "", "hostname": "", "expiry": None}).update(info)

    def leases(self, macs):
        """What is known of these devices: the others are the LAN's."""
        with self._lock:
            return {mac: dict(self._seen[mac]) for mac in macs if mac in self._seen}
