# Home Assistant Omada 附加组件 v6 (无 AVX)

该附加组件将 Omada 控制器 v6 直接引入 Home Assistant。

**这是一个特殊变体，使用不包含 AVX 指令的 MongoDB 二进制文件编译。**
这使得 Omada 控制器 v6 能够在旧版 CPU（如旧的 Celeron、Pentium 或某些 Xeons）上运行，而这些 CPU 通常与 Omada v6 所需的标准 MongoDB 5.0+ 不兼容。

## 兼容性

- **支持：** 不带 AVX 支持的 x86-64 (`amd64`) CPU（例如旧的 Celeron、Pentium 或 Xeon 处理器），以及标准 x86-64 CPU。
- **不支持 ARM64 (`aarch64`)：** AVX 是 x86-64 指令集，该镜像仅针对 `amd64` 构建。
  - **Raspberry Pi 5 (Home Assistant OS)：** 使用 **Omada 稳定版 v6 (HA OS)**。
  - **Raspberry Pi 5 (HA Supervised / 非 HA OS)：** 使用 **Omada 稳定版 v6**。
  - **Raspberry Pi 4 / 3：** 使用 **Omada 稳定版** (v5)，因为这些设备缺少 MongoDB 5.0+ 所需的 ARMv8.2-A 指令。

## 配置

配置选项与标准稳定版 v6 变体相同。有关详细信息，请查看 [主 README](https://github.com/jkunczik/home-assistant-omada#readme)。

## 贡献

此附加组件最初灵感来源于 Matt Bentley 的
[docker-omada-controller](https://github.com/mbentley/docker-omada-controller)
和 jkunczik 的 [home-assistant-omada](https://github.com/jkunczik/home-assistant-omada)。
它包含了一个由 [fenio/omada-controller-no-avx](https://github.com/fenio/omada-controller-no-avx) 启用的无 AVX MongoDB 构建。

除了原始的 docker-omada 控制器外，
此附加组件将所有持久化数据存储到 /data 目录，
使其兼容 Home Assistant。
没有其他人的努力，这个附加组件将不可能实现。
欢迎提供任何关于版本更新或新功能的支持请求。
特别感谢 DraTrav 推动此附加组件前进！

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
