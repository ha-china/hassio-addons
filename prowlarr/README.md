# Home Assistant 附加应用：Prowlarr

我在闲暇时间维护和托管 Home Assistant 的其他附加应用：跟踪上游更改、Home Assistant 更改，并在真实硬件上进行测试需要大量时间（和一些费用）。我大约使用超过 110 个附加应用中的 5-10 个，所以我经常安装测试机器（并购买一些测试服务，如 vpn），即使我自己不常用它们，也要用来排查问题和改进这些附加应用。

如果这个附加应用帮我省了时间或让我的配置更简单，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加应用信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=版本&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fprowlarr%2Fconfig.yaml)
![Entrance](https://img.shields.io/badge/dynamic/yaml?label=Entrance&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fprowlarr%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=架构&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fprowlarr%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=代码库 linting)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=构建者)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有人给我仓库 star！要 star，点击下面的图片，然后它将被显示在右上角。谢谢！_

[![@alexbelgium/hassio-addons 仓库的 star 者名单](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载趋势](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/prowlarr/stats.png)

## 简介

---

[Prowlarr](https://github.com/Prowlarr/Prowlarr) 是一个基于流行的 arr .net/reactjs 栈构建的 indexer 管理器/代理，旨在让您的各种 PVR 应用集成。
此附加应用基于 docker 镜像 https://github.com/linuxserver/docker-prowlarr。

## 安装

---

此附加应用的安装非常直接，与其他任何附加应用的安装没有区别。

1. 将我的附加应用仓库添加到您的 Home Assistant 实例中（在 supervisor 添加附加应用商店右上角，或者如果您已配置了我的 HA，则点击下方按钮）
   [![打开您的 Home Assistant 实例并显示预先填充特定仓库 URL 的添加附加应用仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此附加应用。
1. 点击 `保存` 按钮以存储您的配置。
1. 将附加应用选项设置为您的偏好设置。
1. 启动附加应用。
1. 检查附加应用的日志，查看所有是否顺利。
1. 打开网页界面并调整软件选项。

## 配置

使用附加应用的 `env_vars` 选项来传递额外的环境变量（大写或小写的名称均可）。详见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2 获取详细信息。

Web 界面可在 <http://homeassistant:PORT> 或通过侧边栏中的 Entrance 访问。
配置可以通过应用程序 Web 界面完成，除了以下选项。

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `PGID` | int | `0` | 文件权限的组 ID |
| `PUID` | int | `0` | 文件权限的用户 ID |
| `TZ` | str | | 时区（例如，`Europe/London`） |
| `connection_mode` | list | `ingress_noauth` | 连接模式（ingress_noauth/noingress_auth/ingress_auth） |
| `localdisks` | str | | 本地驱动器挂载路径（例如，`sda1,sdb1,MYNAS`）。在驱动器后添加一个文件夹仅挂载该文件夹，例如 `MYNAS/public` 仅挂载该文件夹，路径为 `/mnt/MYNAS/public`。文件夹挂载需要附加应用版本在 2026-09-19 之后发布。 |
| `networkdisks` | str | | 要挂载的 SMB 共享（例如，`//SERVER/SHARE`） |
| `cifsusername` | str | | 网络共享的 SMB 用户名 |
| `cifspassword` | str | | 网络共享的 SMB 密码 |
| `cifsdomain` | str | | 网络共享的 SMB 域 |
| `smbv1` | bool | `false` | 启用 SMB v1 协议 |

### 连接模式

- `ingress_noauth` - 默认值，禁用入口集成中的认证。
- `noingress_auth` - 禁用入口并移除外部 URL；移除外部（无登录）模式；在应用程序中设置登录（见安全）。
- `ingress_auth` - 启用入口并移除外部（无登录）模式；在应用程序中设置登录（见安全）。

### 示例配置

```yaml
PGID: 0
PUID: 0
TZ: "Europe/London"
connection_mode: "ingress_noauth"
localdisks: "sda1,sdb1"
networkdisks: "//192.168.1.100/indexers"
cifsusername: "indexer"
cifspassword: "password123"
cifsdomain: "workgroup"
smbv1: false
```

### 挂载驱动器

此附加应用支持挂载本地驱动器和其他远程 SMB 共享：

- **本地驱动器**：见 [附加应用中挂载本地驱动器](https://github.com/alexbelgium/hassio-addons/wiki/Mounting-Local-Drives-in-Addons)
- **远程共享**：见 [附加应用中挂载远程共享](https://github.com/alexbelgium/hassio-addons/wiki/Mounting-remote-shares-in-Addons)

## 安全

使用默认配置 `connection_mode: ingress_noauth`，Prowlarr 无需认证即可运行，其直连端口（9696）已公开发布。任何访问网络并能到达该端口的人都可以使用它，无需登录即可更改其设置。在这种情况下，附加应用启动时会记录一条警告信息。为了安全起见，将 `connection_mode` 设置为 `ingress_auth`，并在 Prowlarr 中设置登录（设置 > 常规 > 安全，将 Authentication Required 设置为启用，本地地址不要禁用），或者在附加应用的网络设置中禁用端口并启用 Entrance。

## 支持

在 github 上创建 issue。

## 插图

---

![插图](https://wiki.servarr.com/assets/prowlarr/hist_1_history.png)

[repository]: https://github.com/alexbelgium/hassio-addons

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
