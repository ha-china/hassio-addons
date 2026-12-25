# AutoMorph

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/automorph/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_automorph)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-1.0.0-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-automorph)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> Automated Android APK patching and distribution powered by Morphe Desktop, with Ingress UI, F-Droid & Obtainium repository.

📖 [Documentation](https://github.com/FaserF/hassio-addons/blob/master/automorph/DOCS.md) | 📝 [Changelog](https://github.com/FaserF/hassio-addons/blob/master/automorph/CHANGELOG.md) | 🐛 [Report Issue](https://github.com/FaserF/hassio-addons/issues)

---

## 📖 About

Automated Android APK patching and distribution powered by Morphe Desktop, with Ingress UI, F-Droid & Obtainium repository.

## Features

- **HA Ingress Web UI** (Nginx proxy on port `8099` with SSE anti-buffering for live logs)
- **Direct HTTP API & Repository** on port `8080` (F-Droid `/repo/index-v2.json` & Obtainium `/api/obtainium/export`)
- **Resource-friendly Alpine base** with configurable `low_spec_mode` and `java_max_heap_mb`
- **Optional `ha-revera` auto-discovery** (`local`, `edge`, `stable` channels) exposing status sensors, `revera_automorph_apk_updated` events, and HA services (`revera.automorph_run`, `revera.automorph_run_app`, `revera.automorph_check_updates`)
- **No SMTP required** — email notifications are disabled by default in favor of Home Assistant Telegram automations

---

## ⚙️ Configuration

Configure the app via the **Configuration** tab in the Home Assistant App page.

### Options

```yaml
architecture: arm64-v8a
email_enabled: false
github_token: ''
goopdl_aas_token: ''
goopdl_account_email: ''
java_max_heap_mb: 1024
log_level: info
low_spec_mode: true
max_logs: 5
max_original_packages: 2
max_patched_packages: 2
preferred_endpoint: custom
public_base_url: ''
run_on_startup: false
schedule_time: 03:00
striplibs: true
timezone: Europe/Berlin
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
