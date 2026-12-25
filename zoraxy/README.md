# Home Assistant 附加组件：Zoraxy

我利用业余时间维护此及其他 Home Assistant 附加组件：跟进上游变化、Home Assistant 变化，以及在真实硬件上进行测试耗时耗力（还涉及一些费用）。我通常使用超过 10 个（超过 110 个附加组件）附加组件，因此我定期使用我自己不使用的测试机器（并购买一些测试服务，如 vpn）来排查和改进行附加组件的问题

如果您使用此附加组件节省了时间或使您的设置更简单，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![Version](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fzoraxy%2Fconfig.yaml)
![Arch](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fzoraxy%2Fconfig.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

## 关于

[Zoraxy](https://github.com/tobychui/zoraxy) 是一个具有清洁 Web 管理界面的通用 HTTP 请求（反向）代理和转发工具。它可以用作现代化、积极维护的 Nginx Proxy Manager 替代品：创建反向代理主机、管理 TLS 证书（包括 ACME/Let's Encrypt）、设置重定向、访问规则、基本 Web 服务器等。

此附加组件基于 tobychui 的官方 [docker 镜像](https://github.com/tobychui/zoraxy/tree/main/docker)。

## 安装

此附加组件的安装非常直接，与安装任何其他 Hass.io 附加组件没有区别。

1. 将我的附加组件存储库添加到您的 Home Assistant 实例（在 supervisor 附加组件商店右上角，或如果您已配置我的 HA，则点击下方的按钮）
   [![打开您的 Home Assistant 实例并显示带有特定存储库 URL 预填充的添加附加组件对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此附加组件。
1. 点击“保存”按钮以存储您的配置。
1. 启动附加组件。
1. 检查附加组件的日志，查看一切是否正常。
1. 打开 Web UI 并创建管理员账户。

## 配置

管理 Web UI 通过 Home Assistant 入口（侧边栏）可用，并直接在 `8000` 端口上：`http://homeassistant.local:8000`

入口仅承载管理界面：代理服务始终通过 HTTP 和 HTTPS 端口（默认为 `80` 和 `443`）访问，这些端口必须保持公开。请记住：

- Zoraxy 仍会通过入口要求自己的登录。`NOAUTH` 也会从 `8000` 端口删除登录：如果您启用它，请清除附加组件的网络设置中的该端口。
- 插件接口和 Web SSH 终端可能无法完全通过入口工作；请使用 `8000` 端口。
- 如果 Home Assistant 本身仅通过 Zoraxy 可访问，错误的规则也会切断入口面板。只要您的本地网络上的 `8000` 端口仍然公开，这就是回来的途径：在清除它之前，请确保您在没有 Zoraxy 的情况下可以访问 Home Assistant。

反向代理本身监听 `80`（HTTP）和 `443`（HTTPS）端口。请确保这些端口在主机上没有被占用（例如，未被其他代理附加组件使用），并且如果您想从外部访问您的服务，请在路由器上转发它们。

所有配置、数据库、日志和插件都持久存储在附加组件配置文件夹中（`/app_configs/<slug>_zoraxy/`，在容器中暴露为 `/config`），因此它们即使在附加组件更新和重新启动之后仍然存在。

### 选项

| 选项 | 默认值 | 描述 |
| --- | --- | --- |
| `NOAUTH` | `false` | 禁用管理界面的身份验证（请慎重使用）。 |
| `ZEROTIER` | `false` | 启用 ZeroTier 全球区域网络控制器（使用 `NET_ADMIN` 能力和 `/dev/net/tun`，两者均由附加组件授予）。 |
| `FASTGEOIP` | `false` | 启用高速 GeoIP 查找（使用约 1 GB 额外内存）。 |
| `MDNS` | `true` | 启用 mDNS 服务发现。 |
| `TZ` | - | 时区，例如 `Europe/Brussels`。 |
| `env_vars` | `[]` | 传递任何额外的上游环境变量（例如 `AUTORENEW`, `DB`, `MDNSNAME`, ...）。 |

可以通过 `env_vars` 提供 [Zoraxy docker README](https://github.com/tobychui/zoraxy/tree/main/docker) 中记录的任何其他上游设置：

```yaml
env_vars:
  - name: AUTORENEW
    value: "86400"
  - name: DB
    value: "auto"
```

## 支持

在 [存储库](https://github.com/alexbelgium/hassio-addons) 上创建问题。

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
