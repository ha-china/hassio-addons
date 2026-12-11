# NGINX

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/nginx/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_nginx)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-0.4.19-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-nginx)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> 高性能 NGINX 应用，包含 PHP 8.5、MariaDB 客户端，以及可选的媒体流网关和实时转码器。

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/nginx/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/nginx/CHANGELOG.md) | 🐛 [报告问题](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **实验/ Beta 状态**
>
> 此应用仍处于开发中，或主要为个人使用而开发。
> 尚未进行全面测试，但预计可正常基本运行。

---

## 📖 关于

NGINX 是一款以稳定性、功能丰富性和低资源消耗而闻名的高速 HTTP 服务器和反向代理。此 Home Assistant 应用为 NGINX 提供了 PHP-FPM 8.5、MariaDB 客户端支持，以及可选的**媒体流网关**和包含 Rclone VFS 代理以及硬件加速 (`VAAPI`) / `libx264` 实时转码的功能。

### ✨ 主要特性

- **⚡ 高性能 Web 服务器**：NGINX 1.30，支持 HTTP/HTTPS (`80`/`8324`)、Home Assistant Ingress，以及完整的 PHP 8.5 + MariaDB 客户端支持。
- **🎬媒体流网关 (`stream_gateway`)**：端口 `8097` 上的可选高吞吐量代理，包含磁盘分块缓存和 Rclone VFS 云远程流媒体。
- **🔄 实时随传随转码器**：内置 `/transcode/` FFmpeg H.264 + AAC 转码端点（`VAAPI` 硬件加速配合自动 `libx264` CPU 回退）。
- **🏠 应用集成**：与 Web 服务器应用自动集成，进行 Home Assistant 发现和配置同步。

---

## 🏠 Home Assistant 集成

此 Home Assistant 应用支持 Home Assistant 的 **Web 服务器应用** 集成。
当应用启动时，会自动安装/更新集成。

有关更多信息和配置详情，请参阅 [集成 README](https://github.com/FaserF/ha-webserver)。

---

## ⚙️ 配置

请在 Home Assistant 应用页面的 **配置** 选项卡中配置应用。

### 选项

```yaml
certfile: fullchain.pem
default_conf: default
default_ssl_conf: default
document_root: /share/htdocs
init_commands: []
keyfile: privkey.pem
log_level: notice
php_ini: default
ssl: false
stream_gateway:
  buffer_size: 32M
  cache_dir: /data/rclone_cache
  cache_enabled: true
  cache_path: /share/nginx/stream_cache
  cache_size: 10g
  enabled: false
  port: 8097
  rclone_config: /share/rclone/rclone.conf
  rclone_enabled: false
  rclone_remote: 'cloud_pool_crypt:'
  transcode_enabled: false
  transcode_hwaccel: auto
  transcode_port: 8099
  upstream_url: ''
  vfs_cache_max_age: 24h
  vfs_cache_max_size: 10G
  vfs_cache_mode: full
  vfs_read_ahead: 64M
  vfs_read_chunk_size: 8M
  vfs_read_chunk_size_limit: 64M
website_name: web.local
```

---

## 👨‍💻 致谢与许可证

此项目采用开源协议，并适用 MIT 许可证。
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
