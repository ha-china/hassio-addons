# Paseo

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/paseo/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_paseo)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-0.3.6-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-paseo)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> Autonomous AI Code Studio & Web IDE powered by OmniRoute and OpenCode.

📖 [Documentation](https://github.com/FaserF/hassio-addons/blob/master/paseo/DOCS.md) | 📝 [Changelog](https://github.com/FaserF/hassio-addons/blob/master/paseo/CHANGELOG.md) | 🐛 [Report Issue](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **Experimental / Beta Status**
>
> This App is still in development and/or primarily developed for personal use.
> It is not extensively tested yet, but is expected to work fundamentally.

---

## 📖 About

Paseo brings the full power of an autonomous AI developer environment directly into Home Assistant OS.
Just like the official VS Code / Studio Code Server add-on, Paseo opens directly into your Home Assistant `/config` folder using native Ingress with zero VNC latency. Powered by OmniRoute, Paseo agents can autonomously analyze your home automation setup, write and debug complex automations, fix configuration errors, and commit improvements.

## ✨ Highlights

- 🚀 **Native Ingress Experience**: Integrated directly into Home Assistant's UI without any VNC or desktop window manager overhead.
- 📁 **Automations & Config Out of the Box**: Mounts `/config` as the primary workspace by default.
- 🤖 **OmniRoute AI Integration**: Connects to OmniRoute with cascaded LLM models (`coding-cascade`, `fast-cascade`, `reasoning-latest`).
- 🌐 **Remote Control & Multi-Agent**: Exposes an optional direct port (`6767`) to enable remote steering from your primary Oracle Cloud VM (`https://code.fabiseitz.de`), Hermes Telegram bot, or across Tailscale.
- 🛡️ **Full Local Control**: Runs locally on your hardware with first-party credentials and transparent agent diffs.

---

## ⚙️ Configuration

Configure the app via the **Configuration** tab in the Home Assistant App page.

### Options

```yaml
agy_api_key: ''
agy_url: ''
auto_sync_integrations: true
cpu_priority: low
developer_recommendations: false
enable_ha_mcp: true
github_token: ''
ha_mcp_token: ''
ha_mcp_url: ''
log_level: info
max_memory_mb: 0
mcphub_api_key: ''
mcphub_url: ''
model: omniroute/coding-cascade
omniroute_api_key: ''
omniroute_url: https://omniroute.fabiseitz.de/v1
remote_access: true
small_model: omniroute/fast-cascade
workspace: /homeassistant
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
