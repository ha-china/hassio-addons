# Home Assistant Omada 组件 v6

该组件在 64 位 x86-64 (`amd64`，带 AVX) 和 64 位 ARM (`aarch64`，带 ARMv8.2+) 处理器上直接将 Omada Controller v6 引入 Home Assistant。

## 选择合适的变体

- **运行 Home Assistant OS 的 Raspberry Pi 5：** 请使用 **Omada Stable v6 (HA OS)** 而不是本组件（可在 ARM64 上避免因 HA OS 容器内 MongoDB 8.0 的 tcmalloc 崩溃）。
- **较旧的 x86-64 CPU（无 AVX）：** 请使用 **Omada Stable v6 NO-AVX** 而不是本组件。
- **Raspberry Pi 4 / 较旧的 ARM64 (ARMv8.0)：** Omada Stable v6 无法在 Raspberry Pi 4 上运行（因为 MongoDB 的 CPU 要求）；请使用 **Omada Stable** (v5) 而不是本组件。

要从 v5 升级到 v6，请通过 Omada Web UI 备份您的 v5 配置，并将其恢复到此组件中。有关完整的配置和升级详情，请参阅 [主 README](https://github.com/jkunczik/home-assistant-omada#readme)。

## 贡献

该组件最初灵感来源于 Matt Bentley 的
[docker-omada-controller](https://github.com/mbentley/docker-omada-controller)
以及 jkunczik 的 [home-assistant-omada](https://github.com/jkunczik/home-assistant-omada)，没有他们出色的工作，本组件是不可能实现的。
除了原有的 docker omada controller 外，
本组件将所有持久性数据存储于 /data 目录，
以便与 Home Assistant 兼容。
如果没有其他人的努力，本组件也是无法实现的。
版本更新或新功能的拉取请求（Pull requests）始终热烈欢迎。
特别感谢 DraTrav 推动本组件前进！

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
