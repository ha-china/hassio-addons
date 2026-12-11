# AegisBot

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/AegisBot/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_AegisBot)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-0.7.3-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-aegisbot)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> 专业的 Telegram 群组防御器 — 高级安全、自动化管理与社区维护。

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/AegisBot/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/AegisBot/CHANGELOG.md) | 🐛 [报告问题](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **实验/测试阶段**
>
> 此应用程序仍处于开发中，主要供个人使用。
> 它尚未经过广泛测试，但预期能够基本正常运行。

---

## 📖 关于

专业的 Telegram 群组防御器 — 高级安全、自动化管理与社区维护。

---

## ⚙️ 配置

请在 Home Assistant App 页面的 **配置** 选项卡中配置该应用程序。

### 选项

```yaml
ai_provider: gemini
auto_install_integration: true
database:
  type: sqlite
debug: false
default_locale: en
demo_mode: false
demo_mode_type: ephemeral
developer_mode: false
environment: production
github_repo: FaserF/AegisBot
github_token: ''
log_level: info
project_name: AegisBot
release_type: stable
reset_database: false
secret_key: ''
version: latest
```

---

## 👨‍💻 致谢与许可证

本项目为开源项目，采用 MIT 许可证授权。
由 **FaserF** 维护。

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
