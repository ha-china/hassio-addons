# Epic Games Freebies Claimer (Deprecated)

<!-- DEPRECATION_NOTICE -->
> [!CAUTION]
> **DEPRECATED — NO FURTHER UPDATES**
>
> This add-on is deprecated and will no longer receive any updates or bug fixes.
> All functionality has been replaced natively by **[FaserF/ha-gamesfree](https://github.com/FaserF/ha-gamesfree)**.
<!-- /DEPRECATION_NOTICE -->

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/epicgamesfree/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_epicgamesfree)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-1.0.1-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-epicgamesfree)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> [DEPRECATED] No longer maintained. Replaced by the native FaserF/ha-gamesfree Home Assistant integration.

📖 [Documentation](https://github.com/FaserF/hassio-addons/blob/master/epicgamesfree/DOCS.md) | 📝 [Changelog](https://github.com/FaserF/hassio-addons/blob/master/epicgamesfree/CHANGELOG.md) | 🐛 [Report Issue](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **In-Development App (Edge Channel Only)**
>
> This Home Assistant App is currently in active development and excluded from the stable repository channel.
> While the App wrapper itself may be functional, the underlying upstream software is either in an early development stage or hosted within a private repository.
>
> ## 📦 How to Install via Edge Channel
>
> 1. Click to add the Edge repository:
>    [![Add Edge Repository](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FFaserF%2Fhassio-addons%23edge)
> 2. Or manually add repository in Home Assistant (**Settings** → **Apps** → **App Store** → **⋮** → **Repositories**):
>
>    ```text
>    https://github.com/FaserF/hassio-addons#edge
>    ```
>
> 3. Refresh the App Store (**⋮** → **Check for updates**), find this App under **FaserF's Home Assistant Apps (Edge)**, and click **Install**.

---

## 📖 About

[DEPRECATED] No longer maintained. Replaced by the native FaserF/ha-gamesfree Home Assistant integration.

## 🌟 Features

- 🔄 **Persistent Session Storage**: Stores authentication session cookies and tokens in `/data/session.json`. You login once and stay authenticated across add-on reboots and scheduled runs.
- ⏰ **Automated Claim Scheduler**: Claims free games automatically according to your cron schedule (defaults to **Thursday 17:10 (Europe/Berlin)** when new free games go live).
- 🌐 **Ingress Web Dashboard**: Interactive UI served directly inside your Home Assistant side panel (Port 3000). Check current claims, manually trigger claims, or inspect store items.
- 🔌 **REST API Bridge**: Native REST endpoints (`/api/status`, `/api/claim`, `/api/games`, `/api/auth`) for the [Home Assistant Epic Games Integration (`ha-epicgames`)](https://github.com/FaserF/ha-epicgames).
- 🛡️ **Container Isolation**: Runs safely in its own Docker environment without polluting Home Assistant Core.

## 📦 Installation

1. Add this repository to your Home Assistant Add-on Store:

   ```text
   https://github.com/FaserF/hassio-addons
   ```

2. Search for **Epic Games Freebies Claimer** and click **Install**.
3. Configure your options in the add-on configuration tab if needed.
4. Start the add-on and open the **Web UI** via the sidebar ingress link.

## 🔗 Architecture & Home Assistant Integration

This add-on is designed to work standalone or in synergy with the **[ha-epicgames Custom Integration](https://github.com/FaserF/ha-epicgames)**.

| Feature                                |   Add-on Only    | Standalone Integration  | Integration + Add-on (Recommended) |
| :------------------------------------- | :--------------: | :---------------------: | :--------------------------------: |
| Free Games Calendar & Sensors          | ❌ (Web UI only) |           ✅            |                 ✅                 |
| Background Auto-Claiming               |        ✅        | ⚠️ (Requires HA active) |                 ✅                 |
| Ingress Web Dashboard & Captcha solver |        ✅        |           ❌            |                 ✅                 |
| One-Click "Claim Now" Button in HA     |        ❌        | ⚠️ (API token required) |                 ✅                 |
| Persistent Token Storage (`/data`)     |        ✅        |   ❌ (in HA storage)    |                 ✅                 |

## 📜 License

MIT License. Open Source & Free.

---

## ⚙️ Configuration

Configure the app via the **Configuration** tab in the Home Assistant App page.

### Options

```yaml
auto_claim: true
cron_schedule: 10 17 * * 4
log_level: info
```

---

## 👨‍💻 Credits & License

This project is open-source and available under the MIT License.
Maintained by **FaserF**.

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
