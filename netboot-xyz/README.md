# Netboot.xyz

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/netboot-xyz/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_netboot-xyz)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-2.4.9-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-netboot-xyz)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> 在您本地网络内部部署操作系统的 PXE 服务器

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/netboot-xyz/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/netboot-xyz/CHANGELOG.md) | 🐛 [报告问题](https://github.com/FaserF/hassio-addons/issues)

---

## 📖 项目简介

## 示例配置

`menu.ipxe` 配置文件的示例可以找到 [在 examples 目录中](examples/menu.ipxe)。
该文件演示了如何为 Windows 11、Linux Mint 和 SystemRescue 配置自定义引导入口。

> 在您本地网络内部部署操作系统的 PXE 服务器

---

## ⚙️ 配置

通过 Home Assistant App 页面中的**配置**选项卡来配置该应用。

### 选项

```yaml
dhcp_range: 192.168.1.200
log_level: info
menu_version: latest
path: /media/netboot/image
path_config: /media/netboot/config
```

---

## 👨‍💻 致谢与许可

本项目采用开源协议，遵循 MIT 许可证。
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
