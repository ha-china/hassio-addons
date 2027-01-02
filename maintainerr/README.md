# Home Assistant Add-on: Maintainerr

_"Looks and smells like Overseerr, does the opposite."_

Maintainerr is a rule-based media management tool for your Plex, Jellyfin, or Emby ecosystem. It creates smart collections based on configurable rules (watched status, age, ratings, ...) and can optionally delete unwatched content to keep your library clean.

## About

Maintainerr integrates with:
- **Plex / Jellyfin / Emby** — media server
- **Sonarr / Radarr** — to remove media files
- **Overseerr / Jellyseerr** — to reset requests
- **Tautulli** — for advanced watch statistics

## Installation

1. Add the repository to Home Assistant.
2. Install the **Maintainerr** add-on.
3. Start the add-on.
4. Open the Web UI from the sidebar using Ingress, or on port `6246`.

## Configuration

| Option | Description |
|--------|-------------|
| `TZ` | Timezone (e.g. `Europe/Paris`). Defaults to `Europe/London`. |
| `env_vars` | Extra environment variables passed to the container. |

### Available extra env vars

| Variable | Default | Description |
|----------|---------|-------------|
| `UI_PORT` | `6246` | Change the listening port |
| `BASE_PATH` | _(empty)_ | Serve under a URL subpath |

## Data

Persistent data (database, configuration) is stored in the HA addon config directory and survives add-on updates and reinstalls.

## Support

- [Maintainerr upstream project](https://github.com/maintainerr/maintainerr)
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
