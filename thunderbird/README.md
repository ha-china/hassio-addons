# Home Assistant Add-on: Thunderbird

_Run Thunderbird as an email client inside Home Assistant to access your mailboxes from your home._

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

## About

Thunderbird is a free and open-source email, calendar and chat client developed by MZLA Technologies Corporation, a subsidiary of the Mozilla Foundation.

This add-on is based on the [docker image](https://github.com/jlesage/docker-thunderbird) from [Jocelyn Le Sage](https://github.com/jlesage).

A huge thank to him for the great containers created and maintained.
He's the real hero who needs to be [supported](https://github.com/sponsors/jlesage).

## Difference with the original container

To make it compatible with Home Assistant persistence, the Thunderbird profile (mail accounts, local folders, settings) is remapped to the add-on's `/data` volume, and a `downloads` folder pointing to `/share/thunderbird` is provided for saving attachments. This remapping happens during container initialization, so Thunderbird itself runs as an unprivileged user.

## How to use

Just install, start the container and click on "Open Web UI". You can use "Show in sidebar" for easy access. Everything you do is persisted in Thunderbird, even if you stop the add-on or restart the Home Assistant host.

To save attachments where other add-ons and the host can reach them, use the `downloads` folder (it maps to `/share/thunderbird`).

## File browser and terminal

The underlying image includes an integrated web file manager and a web terminal. Both are disabled by default and can be enabled from the add-on's Configuration tab (`WEB_FILE_MANAGER` and `WEB_TERMINAL`).

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg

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
