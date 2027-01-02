"""What the kernel of Home Assistant OS on PCs has no modules for, as small BPF
programs: the filters of l2_bridge mode, as lanbridge.TcFilters, and in the other
modes, marks on the frames of the devices that have their own internet setting.

Home Assistant OS has the kernel's traffic control modules (clsact, flower,
mirred, ..) on Raspberry Pis, but not on PCs (generic-x86-64). Attaching BPF
programs at the same place (tcx, Linux 6.6 and later) needs no module. There,
iptables also lacks the matches for the bridge's ports and for MAC addresses, so
the programs put marks on the frames for it: see firewall.py.

The programs are attached for as long as this process runs."""

import ctypes
import os
import platform
import struct

import firewall

SYSCALL = {"x86_64": 321, "aarch64": 280}
MAP_CREATE, MAP_UPDATE, MAP_DELETE, PROG_LOAD, LINK_CREATE = 0, 2, 3, 5, 28
MAP_TYPE_HASH = 1
PROG_TYPE_SCHED_CLS = 3
ATTACH = {"ingress": 46, "egress": 47}
MAX_CLIENTS = 4096

# What a program returns. NEXT: go on, also to the programs of others
NEXT, DROP = -1, 2
# Helper functions
MAP_LOOKUP, CLONE_REDIRECT, REDIRECT, LOAD_BYTES = 1, 13, 23, 26
F_INGRESS = 1
# Fields of the frame's context (struct __sk_buff)
CTX_MARK, CTX_PROTOCOL = 8, 16
# Where read_addresses puts the frame's addresses on the stack
DST, SRC = -16, -10


class Program:
    """A minimal assembler: r6 is the context, r7 is free for the filters."""

    def __init__(self):
        self.code = []
        self.labels = {}
        self.op(0xbf, 6, 1)                 # r6 = the context

    def op(self, code, dst=0, src=0, off=0, imm=0):
        self.code.append((code, dst, src, off, imm))

    def label(self, name):
        self.labels[name] = len(self.code)

    def ret(self, value):
        self.op(0xb7, 0, imm=value)
        self.op(0x95)

    def set_mark(self, mark):
        self.op(0xb4, 1, imm=mark)
        self.op(0x63, 6, 1, CTX_MARK)

    def unless_marked(self, mark, target):
        self.op(0x61, 1, 6, CTX_MARK)
        self.op(0x56, 1, off=target, imm=mark)

    def read_addresses(self):
        """A frame too short for them is let through."""
        self.op(0xbf, 1, 6)
        self.op(0xb7, 2, imm=0)
        self.op(0xbf, 3, 10)
        self.op(0x07, 3, imm=DST)
        self.op(0xb7, 4, imm=12)
        self.op(0x85, imm=LOAD_BYTES)
        self.op(0x15, 0, off="read", imm=0)
        self.ret(NEXT)
        self.label("read")

    def unless_to(self, mac, target):
        low, high = struct.unpack("<iH", bytes.fromhex(mac.replace(":", "")))
        self.op(0x61, 1, 10, DST)
        self.op(0x56, 1, off=target, imm=low)
        self.op(0x69, 1, 10, DST + 4)
        self.op(0x56, 1, off=target, imm=high)

    def unless_multicast(self, target):
        self.op(0x71, 1, 10, DST)
        self.op(0x57, 1, imm=1)
        self.op(0x15, 1, off=target, imm=0)

    def unless_in(self, table, address, target):
        """Otherwise, r0 points to the value."""
        self.op(0x18, 1, 1, imm=table)      # r1 = the map, in two instructions
        self.op(0)
        self.op(0xbf, 2, 10)
        self.op(0x07, 2, imm=address)
        self.op(0x85, imm=MAP_LOOKUP)
        self.op(0x15, 0, off=target, imm=0)

    def copy_to(self, ifindex, flags=0):
        self.op(0xbf, 1, 6)
        self.op(0xb7, 2, imm=ifindex)
        self.op(0xb7, 3, imm=flags)
        self.op(0x85, imm=CLONE_REDIRECT)

    def send_to(self, ifindex, flags=0):
        self.op(0xb7, 1, imm=ifindex)
        self.op(0xb7, 2, imm=flags)
        self.op(0x85, imm=REDIRECT)
        self.op(0x95)

    def assemble(self):
        out = b""
        for i, (code, dst, src, off, imm) in enumerate(self.code):
            if isinstance(off, str):
                off = self.labels[off] - i - 1
            out += struct.pack("<BBhi", code, src << 4 | dst, off, imm)
        return out


def programs(mac, mark, index, stations, internet):
    """[(interface, direction, Program)], as lanbridge.host_filters. index: the
    interfaces' numbers, by their role. stations, internet: the maps."""
    def after_marked():
        """What was passed on already goes on, without its mark."""
        p = Program()
        p.unless_marked(mark, "new")
        p.set_mark(0)
        p.ret(NEXT)
        p.label("new")
        p.read_addresses()
        return p

    # From the LAN: what isn't for the host alone also goes to the bridge
    lan_in = after_marked()
    lan_in.unless_to(mac, "others")
    lan_in.ret(NEXT)
    lan_in.label("others")
    lan_in.set_mark(firewall.MARK_LAN)
    lan_in.copy_to(index["uplink"])
    lan_in.set_mark(0)
    lan_in.ret(NEXT)

    # From the host: to the devices, and multicast to both
    host_out = after_marked()
    host_out.unless_multicast("unicast")
    host_out.copy_to(index["wifi"])
    host_out.ret(NEXT)
    host_out.label("unicast")
    host_out.unless_in(stations, DST, "lan")
    host_out.send_to(index["wifi"])
    host_out.label("lan")
    host_out.ret(NEXT)

    # From the devices: to the host as if it came in from the LAN, multicast to
    # both, the rest to the bridge
    wifi_in = Program()
    wifi_in.read_addresses()
    wifi_in.unless_to(mac, "others")
    wifi_in.set_mark(mark)
    wifi_in.send_to(index["upstream"], F_INGRESS)
    wifi_in.label("others")
    wifi_in.unless_multicast("bridge")
    wifi_in.set_mark(mark)
    wifi_in.copy_to(index["upstream"], F_INGRESS)
    wifi_in.label("bridge")
    wifi_in.op(0xb4, 7, imm=firewall.MARK_WIFI)
    wifi_in.unless_in(internet, SRC, "mark")
    wifi_in.op(0x61, 7, 0)                  # r7 = the device's own mark
    wifi_in.label("mark")
    wifi_in.op(0x63, 6, 7, CTX_MARK)
    wifi_in.ret(NEXT)

    # From the devices to the LAN, when the bridge's firewall let it pass
    uplink_in = Program()
    uplink_in.set_mark(mark)
    uplink_in.send_to(index["upstream"])

    # The host gets the devices' traffic above, not through the bridge too. It
    # does get the Wi-Fi's authentication (EAPOL), for hostapd
    bridge_in = Program()
    bridge_in.set_mark(0)
    bridge_in.op(0x61, 1, 6, CTX_PROTOCOL)
    for protocol in (0x0800, 0x0806, 0x86dd):
        bridge_in.op(0x16, 1, off="drop", imm=int.from_bytes(protocol.to_bytes(2, "big"), "little"))
    bridge_in.ret(NEXT)
    bridge_in.label("drop")
    bridge_in.ret(DROP)

    return [("upstream", "ingress", lan_in), ("upstream", "egress", host_out),
            ("wifi", "ingress", wifi_in), ("uplink", "ingress", uplink_in),
            ("bridge", "ingress", bridge_in)]


def mark_program(internet):
    """Marks what comes from the devices in the map, with its values."""
    p = Program()
    p.read_addresses()
    p.unless_in(internet, SRC, "next")
    p.op(0x61, 7, 0)
    p.op(0x63, 6, 7, CTX_MARK)
    p.label("next")
    p.ret(NEXT)
    return p


def _bpf(command, attr):
    number = SYSCALL.get(platform.machine())
    if number is None:
        raise RuntimeError(f"BPF: not supported on {platform.machine()}")
    buf = ctypes.create_string_buffer(attr, len(attr))
    libc = ctypes.CDLL(None, use_errno=True)
    result = libc.syscall(ctypes.c_long(number), ctypes.c_long(command), buf,
                          ctypes.c_long(len(attr)))
    if result < 0:
        raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()))
    return result


def _key(mac):
    return ctypes.create_string_buffer(bytes.fromhex(mac.replace(":", "")), 6)


class InternetMarks:
    """The modes that route: marks for the devices' own internet setting."""

    def __init__(self, wifi):
        self._links = {"wifi": wifi}
        self._fds = []
        self._internet = None
        self._overrides = {}

    def _programs(self, index):
        return [("wifi", "ingress", mark_program(self._internet))]

    def _keep(self, what, command, attr):
        try:
            fd = _bpf(command, attr)
        except OSError as err:
            raise RuntimeError(f"BPF: {what}: {err.strerror}") from None
        self._fds.append(fd)
        return fd

    def _map(self):
        """From MAC addresses to numbers."""
        return self._keep("map", MAP_CREATE,
                          struct.pack("=IIIII", MAP_TYPE_HASH, 6, 4, MAX_CLIENTS, 0))

    def start(self):
        """Raises RuntimeError."""
        self._internet = self._map()
        try:
            index = {role: int(open(f"/sys/class/net/{name}/ifindex").read())
                     for role, name in self._links.items()}
        except OSError as err:
            raise RuntimeError(f"BPF: {err}") from None
        loaded = []
        for role, direction, program in self._programs(index):
            code = program.assemble()
            code_buf = ctypes.create_string_buffer(code, len(code))
            license_buf = ctypes.create_string_buffer(b"MIT")
            loaded.append((role, direction, self._keep(
                f"program for {self._links[role]} {direction}", PROG_LOAD,
                struct.pack("=IIQQIIQII", PROG_TYPE_SCHED_CLS, len(code) // 8,
                            ctypes.addressof(code_buf), ctypes.addressof(license_buf),
                            0, 0, 0, 0, 0))))
        for role, direction, fd in loaded:
            self._keep(f"attach to {self._links[role]} {direction}", LINK_CREATE,
                       struct.pack("=IIIIIIQ", fd, index[role], ATTACH[direction], 0, 0, 0, 0))

    def stop(self):
        while self._fds:
            os.close(self._fds.pop())
        self._internet = None
        self._overrides = {}

    @staticmethod
    def _set(table, mac, value=None):
        """Raises OSError. Without a value: removes it."""
        key = _key(mac)
        if value is None:
            _bpf(MAP_DELETE, struct.pack("=IIQQQ", table, 0, ctypes.addressof(key), 0, 0))
        else:
            val = ctypes.create_string_buffer(struct.pack("=I", value), 4)
            _bpf(MAP_UPDATE, struct.pack("=IIQQQ", table, 0, ctypes.addressof(key),
                                         ctypes.addressof(val), 0))

    def set_internet(self, overrides):
        """{mac: True/False}: the devices whose internet access isn't the
        default. Raises RuntimeError."""
        try:
            for mac in set(self._overrides) - set(overrides):
                self._set(self._internet, mac)
                del self._overrides[mac]
            for mac, allowed in overrides.items():
                if self._overrides.get(mac) != allowed:
                    self._set(self._internet, mac,
                              firewall.MARK_WIFI_ALLOWED if allowed else firewall.MARK_WIFI_DENIED)
                    self._overrides[mac] = allowed
        except OSError as err:
            raise RuntimeError(f"BPF: {err.strerror}") from None


class BpfFilters(InternetMarks):
    """l2_bridge mode: these marks, and passing on the frames."""
    # iptables goes by the marks: see firewall.bridged_rules
    marks = True

    def __init__(self, interface, wifi, uplink, bridge, mac, mark):
        super().__init__(wifi)
        self._links = {"upstream": interface, "wifi": wifi, "uplink": uplink, "bridge": bridge}
        self._mac = mac
        self._mark = mark
        self._stations = None

    def _programs(self, index):
        self._stations = self._map()
        return programs(self._mac, self._mark, index, self._stations, self._internet)

    def add_client(self, mac):
        """Raises RuntimeError."""
        try:
            self._set(self._stations, mac, 1)
        except OSError as err:
            raise RuntimeError(err.strerror) from None

    def remove_client(self, mac):
        try:
            self._set(self._stations, mac)
        except OSError:
            pass
