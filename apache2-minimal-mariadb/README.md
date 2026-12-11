# Apache2 最小化版（含 MariaDB 客户端）

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/apache2-minimal-mariadb/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_apache2-minimal-mariadb)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-3.4.14-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-apache2-minimal-mariadb)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> 带有 MariaDB 客户端和若干 PHP 模块的开源 Web 服务器。

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/apache2-minimal-mariadb/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/apache2-minimal-mariadb/CHANGELOG.md) | 🐛 [反馈问题](https://github.com/FaserF/hassio-addons/issues)

---

## 📖 介绍

此版本的 Apache Web 服务器在性能与功能之间取得了平衡。它包含了 MariaDB 客户端以及与数据库通信所需的 PHP 模块，同时比完整的 Apache2 App 更轻量。推荐给不需要全套 Apache 模块的数据库驱动型应用。

### Apache2 版本对比

| 特性 | Apache2 (完整版) | Apache2 最小化版 | Apache2 最小化版 + MariaDB |
| :--- | :--- | :--- | :--- |
| **PHP 支持** | ✅ 是 (完整版) | ❌ 否 | ✅ 是 (基础版) |
| **MariaDB 客户端** | ✅ 是 | ❌ 否 | ✅ 是 |
| **资源占用** | 🖥️ 较大 | ⚡ 最小 | ⚖️ 中等 |
| **适用场景** | WordPress、完整 CMS | 静态站点 | 简单 PHP 应用 |

---

## 🏠 Home Assistant 集成

此 Home Assistant App 支持 **Web 服务器** 集成。
集成会在 App 启动时自动安装/更新。

更多信息和配置详情，请参阅 [集成说明书](https://github.com/FaserF/ha-webserver)。

---

## ⚙️ 配置

通过 Home Assistant App 页面中的 **配置** 选项卡来配置该 App。

### 选项

```yaml
certfile: fullchain.pem
default_conf: default
default_ssl_conf: default
document_root: /share/htdocs
init_commands: []
keyfile: privkey.pem
log_level: info
php_ini: default
ssl: true
website_name: web.local
```

---

## 👨‍💻 致谢与许可证

本项目是开源软件，采用 MIT 许可证。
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
