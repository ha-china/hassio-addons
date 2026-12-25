# Home Assistant Add-on: Cleanuparr

Automatically removes stuck, stalled, and unwanted downloads from your \*arr applications (Sonarr, Radarr, Lidarr, Readarr, Whisparr) and download clients (qBittorrent, Deluge, Transmission, NZBGet, SABnzbd).

## About

Cleanuparr monitors your download queues and applies configurable rules to:
- Remove stalled or stuck downloads
- Clean up unwanted files
- Notify via Apprise (Discord, Telegram, Slack, email, and 60+ more)

Integrations supported:
- **\*arr**: Sonarr, Radarr, Lidarr, Readarr, Whisparr
- **Download clients**: qBittorrent, Deluge, Transmission, NZBGet, SABnzbd

## Installation

1. Add the repository to Home Assistant.
2. Install the **Cleanuparr** add-on.
3. Start the add-on.
4. Open the Web UI on port `11011`.

## Configuration

| Option | Description |
|--------|-------------|
| `TZ` | Timezone (e.g. `Europe/Paris`). Defaults to `Europe/London`. |
| `PUID` | User ID to run the process as. Defaults to `0` (root). |
| `PGID` | Group ID to run the process as. Defaults to `0` (root). |
| `env_vars` | Extra environment variables passed to the container. |

## Data

Persistent configuration is stored in the HA addon config directory and survives add-on updates and reinstalls.

## Support

- [Cleanuparr upstream project](https://github.com/Cleanuparr/Cleanuparr)
- [Addon repository issues](https://github.com/alexbelgium/hassio-addons/issues)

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
