# Wi-Fi Router

A Wi-Fi access point for your IoT devices, run by Home Assistant on its own Wi-Fi
adapter (the onboard one of a Raspberry Pi, or a USB dongle). Devices get their
addresses from it, and a page in Home Assistant lists them, with router-like
controls for each.

It replaces the Hassio Hotspot and Linux Router apps, which this repository no
longer has: see [moving from them](#moving-from-hassio-hotspot-or-linux-router).

![The app's page](resources/screenshot.png)

## Features

- An access point (WPA2) on 2.4 or 5 GHz, with DHCP and DNS for the devices.
- **Three modes**: _router_, where the devices get a network of their own behind
  Home Assistant; _l2_bridge_, a standard access point: the devices are on your LAN
  and your router gives them their addresses; and _bridge_, where they join your
  LAN without changing Home Assistant's own network connection.
- **Internet and LAN access**, off by default: IoT devices can't phone home.
  Allow or block it for all devices, and override internet access per device.
  Your LAN can always reach the devices, e.g. to open their web page.
- Home Assistant and its apps (the MQTT broker, ESPHome...) are always reachable
  from the Wi-Fi devices, whatever the settings.
- **A page listing the devices**: connected and known ones, their address,
  signal, connection time and traffic. From there:
  - rename a device: its name also becomes its DNS name, e.g. `kitchen-lamp.lan`;
  - reserve its address;
  - set its internet access;
  - disconnect it, block it from connecting, or forget it.
- **Home Assistant entities** through MQTT: the number of connected devices, the
  access point's state, and optionally a device tracker for each device.

## Installation

1. Add this repository to Home Assistant (see the [main page](../README.md#installation)),
   and install the **Wi-Fi Router** app.
2. In the app's **Configuration** tab, set the network name (`ssid`) and its
   `passphrase`, and check `interface`: if it's wrong, the log lists the
   Wi-Fi adapters found.
3. Start the app, and open its page with **Open web UI**, or turn on **Show in
   sidebar** to have it there.

For the entities, install the Mosquitto broker app: the Wi-Fi Router finds it by
itself.

Only one app can use a Wi-Fi adapter: stop any other access point app (Hassio
Hotspot, Linux Router, ...) first. A Wi-Fi adapter used for the access point can't
connect Home Assistant to another Wi-Fi network at the same time.

## Modes

### Router (default)

The devices get a network of their own, `192.168.50.x` by default, with Home
Assistant (`192.168.50.1`) as their gateway and DNS server. What they reach beyond
Home Assistant goes through NAT, with Home Assistant's address, as far as
`client_internet` and `client_lan` allow it.

The network must differ from your LAN's, e.g. `192.168.50.1` when your LAN is
`192.168.1.x`: the app refuses to start on a network that overlaps one of Home
Assistant's.

Your LAN can reach the devices, e.g. to open a device's web page from your
computer, once your router knows where their network is: add a static route on
your router to the devices' network (e.g. `192.168.50.0/24`) through Home
Assistant's LAN address (e.g. `192.168.1.10`).

### IPv6

With `ipv6: true`, router mode gives the devices IPv6 addresses too: Home
Assistant sends router advertisements, so they configure an address themselves
(SLAAC), and DHCPv6 gives one to those that ask. Home Assistant is their IPv6 DNS
server.

- **Network:** by default a unique local network (`fdxx:xxxx:xxxx::/64`) that the
  app picks once and keeps. To use another one, set `ipv6_prefix`, e.g. a `/64`
  your router routes to Home Assistant.
- **Internet:** when Home Assistant has an IPv6 default route, the devices get one
  too, with NAT for a unique local network (a routed network goes out as it is).
  Without it, they get no IPv6 default route, so they keep using IPv4 for the
  internet, and still reach Home Assistant over IPv6 (e.g. for Matter).
- **Access control:** `client_internet`, `client_lan` and the per-device internet
  setting apply to IPv6 as to IPv4. For IPv6, the LAN is unique local addresses
  (`fc00::/7`).
- The page lists each device's IPv6 addresses once it has used them.

Bridge mode has no IPv6 yet: with `ipv6: true`, its devices get IPv4 only. In
l2_bridge mode the devices use your LAN's own IPv6, without this option.

### Bridge

The devices join your LAN: they get LAN addresses, with your router as their
gateway and DNS server, and the LAN reaches them, with no double NAT. Set:

```yaml
mode: bridge
dhcp_start: 192.168.1.230
dhcp_end: 192.168.1.250
client_lan: true
client_internet: true
```

`dhcp_start` and `dhcp_end` are the addresses the app gives to the Wi-Fi devices.
**Your router must not use them**: take them outside its DHCP range, and away from
devices with fixed addresses.

Home Assistant answers the LAN for those addresses and forwards the traffic: this
is "proxy ARP", which leaves Home Assistant's own network setup as it is. Some
consequences:

- On the LAN, the Wi-Fi devices show with Home Assistant's MAC address.
- Broadcasts and multicast, e.g. mDNS discovery, don't cross between the Wi-Fi
  and the LAN. Home Assistant receives them from both.
- The `address`, `netmask` and `dns_servers` options are ignored, and so are DNS
  names like `kitchen-lamp.lan`: your router does DNS.

`client_internet` and `client_lan` work as in router mode.

### L2 bridge

The Wi-Fi and your LAN are one network, as with a standard access point:

```yaml
mode: l2_bridge
client_lan: true
client_internet: true
```

- Your router, or whatever DHCP server your LAN has, gives the devices their
  addresses, with its reservations by MAC address. Fixed addresses work too.
- Broadcasts, multicast (mDNS discovery) and IPv6 cross between the Wi-Fi and the LAN.
- On the LAN, each device shows with its own MAC address.

**Home Assistant must be connected with a cable**: a Wi-Fi connection can't be
bridged.

Home Assistant's own network connection and settings stay as they are: the app passes
the devices' traffic on between the Wi-Fi and the Ethernet interface, with traffic
control (`tc`) filters, or BPF programs where the kernel lacks those, and a small
internal bridge, `br-wifi`. They are gone when the app stops, and after a reboot.

Things to know:

- Coming from router mode, the devices get new addresses. Update what has the old ones:
  integrations in Home Assistant, and devices set to reach it at `192.168.50.1`.
- It needs traffic control modules or BPF (Linux 6.6 or later) in Home Assistant's
  kernel. Home Assistant OS has the first on the Raspberry Pi 5, and the second on PCs
  (generic-x86-64). If both are missing, the app says so in its log, and stops. Router
  and bridge mode don't need them.
- When Home Assistant runs in a virtual machine, its virtual network card must allow
  other MAC addresses ("promiscuous mode" and "forged transmits" in VMware, for example).
- When a device moves to another access point of your LAN without signing off, Home
  Assistant itself may not reach it for up to 5 minutes.
- `address`, `netmask`, `dhcp_start`, `dhcp_end`, `lease_hours`, `dns_servers`,
  `dnsmasq_options` and `ipv6` are ignored: the app runs no DHCP or DNS server.
- The page shows a device's address once it has seen it on the network, and has no
  address reservation: reserve addresses on your router.
- With `client_lan` off, the devices still reach your LAN's DHCP and DNS servers, and
  their broadcasts and mDNS don't reach the LAN. For IPv6, LAN means unique local and
  link-local addresses: devices of your LAN with a public IPv6 address count as
  internet.

## Access control

| Setting | What it does |
| --- | --- |
| `client_internet` | The devices may reach the internet. Each device can be allowed or blocked on the page. |
| `client_lan` | The devices may reach the LAN. The LAN can always reach the devices. |
| `client_isolation` | The devices can't reach each other on the Wi-Fi. |
| Block (on the page) | The device is disconnected, and can't connect again until unblocked. |

The app's firewall rules only handle traffic between the Wi-Fi and the LAN or the
internet, in chains of their own (`WIFI-ROUTER`), and are removed when the app stops.

## Home Assistant entities

With MQTT, a **Wi-Fi _\<ssid\>_** device with:

- **Connected clients**: the number of connected devices, with their names in the
  `clients` attribute;
- **Access point**: on while the access point runs;
- with `device_trackers` on, a device tracker for each device that has connected:
  _home_ while it is connected, with its IP, IPv6 and MAC addresses as attributes.

## Options

Each option is described in the Configuration tab. Some details:

- `channel`: `0` for the default, 6 on 2.4 GHz and 36 on 5 GHz.
- `country`: needed for most 5 GHz channels, e.g. `NL`.
- `dhcp_start` and `dhcp_end`: in router mode, by default `.100` to `.200` of a
  `/24` network.
- `upstream_interface`: the interface towards the LAN and the internet, by default
  the one with the default route.
- `hostapd_options` and `dnsmasq_options`: extra configuration lines, which
  override the app's, e.g. `ht_capab=[HT40+]` for hostapd.

## Moving from Hassio Hotspot or Linux Router

The old apps keep running where they are installed, but get no more updates.
Note their options, uninstall the old app, then set the Wi-Fi Router's options:

| Hassio Hotspot | Linux Router | Wi-Fi Router |
| --- | --- | --- |
| `ssid` | `ssid` | `ssid` |
| `wpa_passphrase` | `passphrase` | `passphrase` |
| `channel` | `channel` | `channel` |
| `interface` | `interface` | `interface` |
| `address`, `netmask` | `address` | `address`, `netmask` |
| `internet_interface` | | `upstream_interface` |
| `allow_internet` | `allow_internet` | `client_internet` |
| | `allow_lan` | `client_lan` |
| `hide_ssid` | `hide_ssid` | `hide_ssid` |
| `dhcp_start`, `dhcp_end` | | `dhcp_start`, `dhcp_end` |
| `dhcp_dns` | | `dns_servers` |
| `lease_time` (seconds) | | `lease_hours` |
| `static_leases` | | Reserve the address on the page |

With the same name, passphrase and addresses, the devices reconnect by
themselves. Once they have, reserve the addresses your static leases gave.

## Troubleshooting

- **`Could not connect to kernel driver`**: something else uses the Wi-Fi
  adapter, usually another access point app. Stop it, and restart this one.
- **The devices can't reach the internet**: turn on `client_internet`, or allow
  it for the device on the page.
- **A device's web page doesn't open from the LAN**: in router mode, add the
  route to the devices' network on your router (see [Router](#router-default)).
- **No signal strength**: some adapters, like the onboard Wi-Fi of Raspberry Pis,
  don't measure it in access point mode.
- **Devices drop or fail to connect**: the onboard Wi-Fi of Raspberry Pis handles
  few devices well. A USB adapter that supports access point mode is more reliable.
  `log_level: debug` shows more of what hostapd does.

---

**⚠️ This resource is intended to help Chinese Home Assistant users more easily install excellent add-ons. If you are not a Chinese user, please read repository readme first**

**⚠️ 这个资源用来帮助中国Home Assistant用户更容易地安装优秀的插件。如果您不是中国用户，请先阅读仓库的README，以下为收集者（汉化，加速）信息，非原作者信息**

---

## 📱 关注我

扫描下面二维码，关注我。有需要可以随时给我留言：

<img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/WeChat_QRCode.png" width="50%" /> 📲

## ☕ 赞助支持

如果您觉得我花费大量时间维护这个库对您有帮助，欢迎请我喝杯奶茶，您的支持将是我持续改进的动力！

<div style="display: flex; justify-content: space-between;">
  <img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/1_readme/Ali_Pay.jpg" height="350px" />
  <img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/1_readme/WeChat_Pay.jpg" height="350px" />
</div> 💖

感谢您的支持与鼓励！
