# Google Auth Hub

<img src="https://raw.githubusercontent.com/FaserF/hassio-addons/master/googlehome/logo.png" width="100" alt="Logo" />

[![Open your Home Assistant instance and show the app dashboard.](https://my.home-assistant.io/badges/supervisor_addon.svg)](https://my.home-assistant.io/redirect/supervisor_addon/?addon=605cee21_googlehome)
[![Home Assistant App](https://img.shields.io/badge/home%20assistant-app-blue.svg)](https://www.home-assistant.io/apps/)
[![Docker Image](https://img.shields.io/badge/docker-1.0.2-blue.svg?logo=docker&style=flat-square)](https://github.com/FaserF/hassio-addons/pkgs/container/hassio-addons-googlehome)
![Project Maintenance](https://img.shields.io/badge/maintainer-FaserF-blue?style=flat-square)

> Home Assistant（Google 家居与查找我的设备）的统一 Google 认证与 Token 中心。

📖 [文档](https://github.com/FaserF/hassio-addons/blob/master/googlehome/DOCS.md) | 📝 [更新日志](https://github.com/FaserF/hassio-addons/blob/master/googlehome/CHANGELOG.md) | 🐛 [报告问题](https://github.com/FaserF/hassio-addons/issues)

---

## 📖 简介

**Google Auth Hub**（原 Google Home Token Hub）是专为 Home Assistant 设计的零接触认证网关和 Token 管理应用。它提取持久的 Google 主控令牌 (`aas_et/...`)，生成 ADM OAuth 令牌，并捕获端到端加密 (E2EE) `shared_key` 值——完全在无头模式下运行，或通过内置的 **交互式实时浏览器**直接在 Home Assistant Ingress 中捕获。

它为 **[ha-googlehome](https://github.com/FaserF/ha-googlehome)**（包含完整的配置流程、双因素认证、重新认证、重新配置以及混合自动唤醒兼容性）和 **[BSkando/GoogleFindMy-HA](https://github.com/BSkando/GoogleFindMy-HA)** v1.9+ 提供动力，无需外部脚本或桌面工具。

## ✨ 特性

- 🔑 **In-HA Google 登录与 2FA：** 在 `ha-googlehome` 内部或通过 Ingress Web UI 直接完成完整的 Google 认证、2FA 提示或手动 Token 同步。
- 🖥️ **内置交互式实时浏览器 (CDP)：** 轻量级点击/打字浏览器画布直接位于 Ingress 中，每当 Google 请求屏幕锁定确认、验证码或交互式验证时——无需 Xvfb 或 noVNC。
- 🔌 **Supervisor 自动发现与混合自动唤醒：** 宣布 `google_home` 发现给 Home Assistant Supervisor（`ha-googlehome` 在重新认证时自动唤醒应用程序，即使处于自动停止状态）。
- 📍 **傻瓜式 Google 查找我的设备 (`GoogleFindMy-HA` v1.9+) 向导：**
  - 实时就绪检查清单，验证 Email、`aas_token` (`aas_et/...`)、ADM 令牌和 64 字符十六进制`shared_key`（防止 `keys_missing` 错误）。
  - **一键原子部署**到 `/config/custom_components/googlefindmy/Auth/secrets.json`，供`GoogleFindMy-HA` 的内置 `SecretsJSONWatcher` 使用。
  - **一键复制、下载 `secrets.json` 以及分步粘贴指南**，轻松实现手动设置。
- 📦 **自动安装与更新：** 在 Home Assistant 中自动安装并保持 `ha-googlehome` 为最新状态。

## 🔗 支持的集成

1. **[ha-googlehome](https://github.com/FaserF/ha-googlehome)**
   - 针对 Google 家居/Nest 扬声器和云设备定制的 Home Assistant 集成。
   - 由 Supervisor 自动发现，支持 In-HA 登录/2FA、混合自动唤醒和静默 Token 恢复。

2. **[GoogleFindMy-HA (BSkando/GoogleFindMy-HA)](https://github.com/BSkando/GoogleFindMy-HA)**
   - 针对 Home Assistant 的 Google 查找我的设备跟踪器集成（v1.9+）。
   - 支持一键原子 `secrets.json` 部署（`SecretsJSONWatcher`）以及验证后的复制/下载导出。

---

## ⚙️ 配置

通过在 Home Assistant App 页面的 **配置** 选项卡中配置应用程序。

### 选项

```yaml
auto_install_integration: true
auto_stop_timeout: 60
github_token: ''
log_level: info
```

---

## 👨‍💻 致谢与许可

本项目的源代码是开源的，并采用 MIT 许可证授权。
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
