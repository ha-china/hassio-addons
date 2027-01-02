# Changelog

## [1.2.2] Blocking works on PCs

Fixes for Home Assistant OS on PCs (generic-x86-64), whose kernel lacks some
iptables features. Router and bridge mode were affected:

- `client_lan: false` had no effect with `client_internet: true`: the devices could
  reach the LAN. What is blocked is now dropped where the kernel can't reject it.
- The internet setting per device, on the page, had no effect. It now uses a small
  BPF program there, for IPv4 and IPv6.

On all hosts:

- The page refuses an internet setting that can't be applied, marks a saved one
  that isn't in place as "not applied", and says so when other firewall rules fail.

## [1.2.1] l2_bridge mode on PCs

- l2_bridge mode starts on Home Assistant OS for PCs (generic-x86-64), where it
  stopped with "Specified qdisc kind is unknown" (#48): that kernel has no traffic
  control (tc) modules, so the app uses small BPF programs there instead. The app
  asks for one more privilege for this, `BPF`. Where tc works, e.g. on the
  Raspberry Pi 5, nothing changes.

## [1.2.0] A real bridge to the LAN

- New mode `l2_bridge` (#48): the Wi-Fi and the LAN become one network, as with a
  standard access point. The devices get their addresses from the LAN's own DHCP
  server, with its reservations, or have fixed ones; broadcasts, mDNS and IPv6
  cross. It needs Home Assistant on the LAN with a cable.
- Home Assistant's own connection and network settings stay as they are: the app
  links the Wi-Fi to the Ethernet interface with traffic control (tc) filters,
  which are gone when it stops, and after a reboot.
- The internet and LAN settings, per device too, work in this mode. Address
  reservations are the LAN's DHCP server's, so the page doesn't offer them.
- The router and bridge modes stay as they were.

## [1.1.0] IPv6

- IPv6 in router mode, with the new `ipv6` option (#45): router advertisements
  (SLAAC) and DHCPv6 on a unique local network the app picks, or on the one in
  `ipv6_prefix`. With IPv6 internet on Home Assistant, the devices reach it too,
  with NAT for a unique local network; without it, they get no IPv6 default
  route. The internet and LAN settings, per device too, apply to IPv6 as to IPv4.
- The page and the device trackers show the devices' IPv6 addresses.

## [1.0.3] Bridge mode, and devices behind a range extender

- Bridge mode starts again: it turns on proxy ARP through netlink when the
  container's `/proc/sys` is read-only, which stopped it with "Cannot turn on
  proxy ARP on end0: Read-only file system" (#47).
- Devices connected through a range extender show as connected, "via" the
  extender, when they answer at their address (#46). The extender connects
  them under its own MAC address, so the access point only sees the extender.
  Disconnecting, blocking and the internet setting per device act on MAC
  addresses, so they don't reach these devices: set them on the extender.

## [1.0.2] Maintenance

- Calls the Supervisor API through its socket, which replaces calls over TCP
  (Supervisor reported "called the Supervisor API over TCP" as a repair).
- Builds without `build.yaml`, which the Supervisor deprecated.

## [1.0.1] The LAN can reach the devices

- The LAN can always reach the Wi-Fi devices, e.g. to open a device's web page from
  a computer. `client_lan` now only decides whether the devices may reach the LAN.
  In router mode, this needs a route to the devices' network on the LAN's router.
- Only connections from private (LAN) addresses get to the devices.

## [1.0.0] First release

Replaces the Hassio Hotspot and Linux Router apps, with an engine of its own
(hostapd, dnsmasq and iptables, driven by a Python service).

- A page in Home Assistant listing the connected and known devices: address,
  signal, connection time, traffic. Rename a device, reserve its address, set its
  internet access, disconnect, block or forget it (#9).
- Home Assistant entities through MQTT: connected devices, access point state,
  and optional device trackers (#9).
- Bridge mode: the devices join the LAN, with no double NAT (#41).
- Home Assistant and its apps (e.g. the MQTT broker) are always reachable from
  the devices, whatever the internet and LAN settings (#31, #39, #40).
- Internet access works next to Docker's firewall rules, and the app's rules are
  removed when it stops (#13).
- Starts when Wi-Fi is blocked by rfkill (#32).
- Refuses a network that overlaps the LAN, which made the host unreachable (#22).
- Addresses are validated, with clear messages (#29).
