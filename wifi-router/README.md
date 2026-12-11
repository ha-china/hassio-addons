# Wi-Fi 路由器

这是一个用于 IoT 设备的 Wi-Fi 接入点，由 Home Assistant 运行在其自身的 Wi-Fi 适配器上（如 Raspberry Pi 的板载适配器或 USB 适配器）。设备从中获取地址，Home Assistant 中的页面会列出这些设备，并提供类似路由器的控制功能。

它替代了不再存在的 Hassio Hotspot 和 Linux Router 应用程序：请参阅 [从它们迁移](#moving-from-hassio-hotspot-or-linux-router)。

![应用程序页面](resources/screenshot.png)

## 功能

- 在 2.4 GHz 或 5 GHz 频段上提供一个接入点（WPA2），并提供给设备的 DHCP 和 DNS 服务。
- **两种模式**：`router` 模式，设备在 Home Assistant 之后拥有自己的网络；`bridge` 模式，它们加入您的局域网，且无双重 NAT。
- **互联网和局域网访问**，默认关闭：IoT 设备无法“打电话给家”。允许或阻止所有设备的访问，也可以为每个设备单独设置。您的局域网永远可以连接到这些设备，例如为了打开其网页。
- 无论设置如何，Home Assistant 及其应用程序（MQTT 代理、ESPHome 等）始终对 Wi-Fi 设备可访问。
- **列出设备的页面**：显示已连接和已知的设备、地址、信号强度、连接时间和流量。从上图中：
  - 重命名设备：其名称也将成为其 DNS 名称，例如 `kitchen-lamp.lan`；
  - 保留其地址；
  - 设置其互联网访问权限；
  - 断开连接、阻止其连接或遗忘它。
- **通过 MQTT 的 Home Assistant 实体**：已连接设备的数量、接入点的状态，以及可选的每个设备的设备跟踪器。

## 安装

1. 将此仓库添加到 Home Assistant（参见 [主页面](../README.md#installation)），并安装 **Wi-Fi Router** 应用程序。
2. 在应用程序的 **配置** 选项卡中，设置网络名称 (`ssid`) 及其 `passphrase`，并检查 `interface`：如果错误，日志将列出找到的 Wi-Fi 适配器。
3. 启动应用程序，使用 **Open web UI** 打开其页面，或启用 **在侧边栏中显示** 以使其出现在那里。

对于实体，请安装 Mosquitto 代理应用程序：Wi-Fi Router 会自动找到它。

只有一个应用程序可以使用 Wi-Fi 适配器：在开始之前，请先停止任何其他接入点应用程序（Hassio Hotspot、Linux Router 等）。用于接入点的 Wi-Fi 适配器不能同时让 Home Assistant 连接到另一个 Wi-Fi 网络。

## 模式

### 路由器（默认）

设备拥有自己的网络，默认地址为 `192.168.50.x`，Home Assistant (`192.168.50.1`) 作为它们的网关和 DNS 服务器。超过 Home Assistant 它们能访问的内容将通过 NAT 进行，使用 Home Assistant 的地址，只要 `client_internet` 和 `client_lan` 允许。

该网络必须与您的局域网不同，例如当您的局域网为 `192.168.1.x` 时，使用 `192.168.50.1`：如果网络重叠 Home Assistant 的网络之一，该应用程序将拒绝启动。

一旦您的路由器知道它们的网络位置，您的局域网就可以访问设备，例如从您的计算机打开设备的网页：在您的路由器上为设备网络（例如 `192.168.50.0/24`）添加静态路由，通过 Home Assistant 的局域网地址（例如 `192.168.1.10`）。

### 桥接

设备加入您的局域网：它们获得局域网地址，您的路由器作为它们的网关和 DNS 服务器，且局域网可访问它们，无双重 NAT。设置：

```yaml
mode: bridge
dhcp_start: 192.168.1.230
dhcp_end: 192.168.1.250
client_lan: true
client_internet: true
```

`dhcp_start` 和 `dhcp_end` 是应用程序分配给 Wi-Fi 设备的地址。**您的路由器不能使用它们**：将它们放在其 DHCP 范围之外，并远离具有固定地址的设备。

Home Assistant 对这些地址回应局域网流量，并转发该流量：这是“代理 ARP"，这使得 Home Assistant 自身的网络设置保持不变。一些后果：

- 在局域网中，Wi-Fi 设备显示其 MAC 地址为 Home Assistant 的 MAC 地址。
- 广播和多播（例如 mDNS 发现）不会在 Wi-Fi 和局域网之间传输。Home Assistant 从两者接收它们。
- `address`、`netmask` 和 `dns_servers` 选项将被忽略，因此 DNS 名称（如 `kitchen-lamp.lan`）也将被忽略：您的路由器负责 DNS。

`client_internet` 和 `client_lan` 的工作方式与路由器模式相同。

## 访问控制

| 设置 | 作用 |
| --- | --- |
| `client_internet` | 设备可以访问互联网。每个设备都可以在页面上允许或阻止访问。 |
| `client_lan` | 设备可以访问局域网。局域网永远可以访问设备。 |
| `client_isolation` | Wi-Fi 上的设备不能互相访问。 |
| 阻止（在页面上） | 设备被断开，并在解除阻止前无法再次连接。 |

应用程序的防火墙规则仅处理 Wi-Fi 与局域网之间或互联网之间的流量，使用独立链（`WIFI-ROUTER`），并在应用程序停止时移除。

## Home Assistant 实体

通过 MQTT，配备 `Wi-Fi _<ssid>_` 的：

- **已连接的客户端**：已连接设备的数量及其名称（存储在 `clients` 属性中）；
- **接入点**：在接入点运行时；
- 启用 `device_trackers` 时，为每个已连接的设备提供一个设备跟踪器：
  - 当连接时显示 `_home_`，具有 IP 和 MAC 地址作为属性。

## 选项

每个选项在配置选项卡中都有描述。一些细节：

- `channel`：`0` 为默认值，2.4 GHz 为 6，5 GHz 为 36。
- `country`：大多数 5 GHz 通道的必需信息，例如 `NL`。
- `dhcp_start` 和 `dhcp_end`：在路由器模式下，默认为 `/24` 网络的 `.100` 到 `.200`。
- `upstream_interface`：面向局域网和互联网的网络接口，默认为具有默认路由的接口。
- `hostapd_options` 和 `dnsmasq_options`：额外的配置行，覆盖应用程序的设置，例如 `ht_capab=[HT40+]` 用于 hostapd。

## 从 Hassio Hotspot 或 Linux Router 迁移

旧应用程序在其安装位置继续运行，但不再更新。请记录它们的选项，卸载旧应用程序，然后设置 Wi-Fi Router 的选项：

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
| `lease_time` (秒) | | `lease_hours` |
| `static_leases` | | 在页面上保留地址 |

使用相同的名称、密码和地址，设备将自行重新连接。一旦连接，请保留静态租约所给予的地址。

## 故障排除

- **`Could not connect to kernel driver`**：其他东西使用了 Wi-Fi 适配器，通常是为了使用另一个接入点应用程序。停止它并重新启动此应用程序。
- **设备无法访问互联网**：启用 `client_internet`，或在页面上允许该设备。
- **从局域网无法打开设备的网页**：在路由器模式下，为您的路由器添加工具为设备网络的路由（参见 [路由器](#router-default)）。
- **没有信号强度**：某些适配器（如 Raspberry Pi 的板载 Wi-Fi）在接入点模式下无法测量它。
- **设备断开或无法连接**：Raspberry Pi 的板载 Wi-Fi 对设备的处理能力有限。支持接入点模式的 USB 适配器更可靠。`log_level: debug` 可以显示更多信息关于 hostapd 做了什么。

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
