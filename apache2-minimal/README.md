# Apache2 Minimal

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/apache2-minimal/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_apache2-minimal)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-3.4.13-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-apache2-minimal)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> 无需 PHP 且额外模块最少的开源 Web 服务器。

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/apache2-minimal/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/apache2-minimal/CHANGELOG.md) | 🐛 [报告问题](https://github.com/FaserF/hassio-addons/issues)

---

## 📖 关于

Apache HTTP 服务器的一款轻量级、注重安全性的版本。该应用提供了一个精简的 Web 服务器，优化用于静态内容和性能。它排除了 PHP 和额外模块，以减小占用和攻击面，使其非常适合简单的 HTML 网站、文档或资产托管。

### Apache2 变体对比

| 功能 | Apache2 (完整版) | Apache2 Minimal | Apache2 Minimal + MariaDB |
| :--- | :--- | :--- | :--- |
| **PHP 支持** | ✅ 支持 (完整版) | ❌ 不支持 | ✅ 支持 (基础版) |
| **MariaDB 客户端** | ✅ 支持 | ❌ 不支持 | ✅ 支持 |
| **占用空间** | 🖥️ 大 | ⚡ 最小 | ⚖️ 中等 |
| **最佳用途** | WordPress，完整 CMS | 静态网站 | 简单的 PHP 应用 |

---

## 🏠 Home Assistant 集成

该 Home Assistant 应用支持 Home Assistant 的 **Web 服务器应用** 集成。
集成自动在安装/更新应用时安装/更新。

有关更多信息和配置细节，请参阅 [集成 README](https://github.com/FaserF/ha-webserver)。

---

## ⚙️ 配置

请在 Home Assistant 应用页面的 **配置** 选项卡中配置该应用。

### 选项

```yaml
certfile: fullchain.pem
default_conf: default
default_ssl_conf: default
document_root: /share/htdocs
init_commands: []
keyfile: privkey.pem
log_level: info
ssl: true
website_name: web.local
```

---

## 👨‍💻 致谢与许可

本项目是开源项目，采用 MIT 许可证发行。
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
