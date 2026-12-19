# Imapsync

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/imapsync/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_imapsync)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-0.4.9-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-imapsync)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> Sync IMAP accounts easily and reliably.

📖 [Documentation](https://github.com/FaserF/hassio-addons/blob/master/imapsync/DOCS.md) | 📝 [Changelog](https://github.com/FaserF/hassio-addons/blob/master/imapsync/CHANGELOG.md) | 🐛 [Report Issue](https://github.com/FaserF/hassio-addons/issues)

---

> [!CAUTION]
> **Experimental / Beta Status**
>
> This App is still in development and/or primarily developed for personal use.
> It is not extensively tested yet, but is expected to work fundamentally.

---

## 📖 About

Imapsync is the industry-standard utility designed for heavy-duty mail migration, backup, and mailbox synchronization between any two IMAP servers.

### ✨ Features

* **Incremental Sync**: Only transfers new and modified messages on subsequent runs.
* **Multi-Account Support**: Configure and sync multiple independent account pairs in a single schedule.
* **Modern OAuth2 Support**: Full OAuth2 support for Google (Gmail) and Microsoft (Outlook/Office 365).
* **Flexible Filtering**: Granular inclusion/exclusion of folders, max age, and size limits.

---

## ⚙️ Configuration

Configure the app via the **Configuration** tab in the Home Assistant App page.

### Options

```yaml
jobs:
  - additional_cli_args: []
    delete_after_sync: false
    destination_auth_type: password
    destination_host: imap.example.net
    destination_oauth2_client_id: ''
    destination_oauth2_client_secret: ''
    destination_oauth2_refresh_token: ''
    destination_oauth2_tenant_id: ''
    destination_password: ''
    destination_user: dest@example.net
    dry_run: false
    excluded_folders: []
    included_folders: []
    max_age: 0
    max_size: 0
    source_auth_type: password
    source_host: imap.example.com
    source_oauth2_client_id: ''
    source_oauth2_client_secret: ''
    source_oauth2_refresh_token: ''
    source_oauth2_tenant_id: ''
    source_password: ''
    source_user: source@example.com
    subscribe_folders: true
    sync_gmail_labels: false
    sync_internal_dates: true
log_level: info
sync_interval: 3600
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
