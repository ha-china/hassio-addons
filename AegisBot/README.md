# AegisBot

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/AegisBot/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_AegisBot)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-0.8.4-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-aegisbot)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> Professional Telegram Group Defender — PostgreSQL + pgvector, OmniRoute AI Cascades, Automated Moderation, and Community Management.

📖 [Documentation](https://faserf.github.io/hassio-addons/store/aegisbot/) | 📝 [Changelog](https://github.com/FaserF/hassio-addons/blob/master/AegisBot/CHANGELOG.md) | 🐛 [Report Issue](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **Experimental / Beta Status**
>
> This App is still in development and/or primarily developed for personal use.
> It is not extensively tested yet, but is expected to work fundamentally.

---

## 📖 About

<!-- companion:start -->
> **Paired Integration (Auto-installed companion):** [`FaserF/ha-aegisbot`](https://faserf.github.io/ha-aegisbot/) (domain `aegisbot`) — [Docs](https://faserf.github.io/ha-aegisbot/) · [Issues](https://github.com/FaserF/ha-aegisbot/issues) · [Repository](https://github.com/FaserF/ha-aegisbot) <!-- eco:keep --> · Auto-installed on startup.
<!-- companion:end -->

Professional Telegram Group Defender powered by **PostgreSQL + pgvector** (hybrid semantic + full-text knowledge base) and **OmniRoute AI cascades** for automated moderation, antispam, and community management.

Builds support a **zero-token `FaserF/repo-template@v12` fallback** for `@faserf/*` frontend assets when `NODE_AUTH_TOKEN` / `github_token` is not provided.

---

## ⚙️ Configuration

Configure the app via the **Configuration** tab in the Home Assistant App page.

### Options

```yaml
aegis_node_role: standby
ai_cascade_coding: auto/coding
ai_cascade_embed: embed-latest
ai_cascade_fast: auto/fast
ai_cascade_reasoning: reasoning-latest
ai_cascade_security: security-threat-cascade
ai_cascade_smart: auto/smart
ai_cascade_stt: stt-latest
ai_cascade_vision: vision-cascade
auto_install_integration: true
database:
  postgresql_database: aegisbot
  postgresql_host: ''
  postgresql_password: ''
  postgresql_port: 5432
  postgresql_user: aegisbot
debug: false
default_locale: en
demo_mode: false
demo_mode_type: ephemeral
developer_mode: false
environment: production
github_repo: FaserF/AegisBot
github_token: ''
log_level: info
mcp_auth_mode: hybrid
mcp_enabled: true
mcp_oidc_default_scope: aegisbot:read
mcp_resource_uri: ''
oidc_client_id: ''
oidc_client_secret: ''
oidc_enabled: false
oidc_force_sso: false
oidc_issuer_url: ''
oidc_provider_name: SSO via OIDC
oidc_redirect_uri: ''
omniroute_api_key: ''
omniroute_base_url: ''
project_name: AegisBot
release_type: stable
reset_database: false
secret_key: ''
version: latest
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
