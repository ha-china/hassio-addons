[![Signal logo](logo.png)](https://www.signal.org/)

# Signal Messenger

使用此附加组件，借助打包的 [Signal CLI REST API](https://github.com/bbernhard/signal-cli-rest-api)，在 Home Assistant 中发送和接收 Signal 消息。

## 快速开始

1. 将 [生产仓库](https://github.com/haberda/hassio_addons) 添加到 Home Assistant 应用的附加组件商店中，并安装 **Signal Messenger**。
2. 选择您的选项并启动附加组件。为了实现持续接收，我们推荐 `json-rpc`；`json-rpc-native` 是原生替代方案。
3. 安装配套 [Signal Messenger REST 集成](https://github.com/haberda/signal-integration)，然后选择正在运行的附加组件并链接或选择您的 Signal 账户。

您也可以在附加组件中选择 **Open Web UI** 来链接账户、管理群组和设备，并发送测试消息。管理界面仅通过 Home Assistant 入口可用，默认启用暗色模式，并可选浅色主题。它与集成协同工作，且不占用接收的消息通知。

配套集成提供基于 UI 的 Setup 配置、通知实体、消息事件、应答（自动回复）、警报确认以及可选的 Assist 对话。有关安装细节和接收权限的说明，请参阅 [Setup 配置指南](DOCS.md)。

`AUTO_RECEIVE` 默认关闭，以避免与集成在 `normal` 或 `native` 模式下的接收竞争。仅在用于仅发送配置的 setup 环境中才将其打开。

## 文档与安全

有关配置、网络、故障排除和安全指导， please 阅读 [DOCS.md](DOCS.md)。（注：此处“ please"应为原文拼写保留，实际语境应为“请”）

REST API 没有内置认证：请将其放置在可信网络中，并将其端口不对互联网进行暴露。

关于直接 API 使用，请参阅 [上游 API 参考](https://bbernhard.github.io/signal-cli-rest-api/)。Home Assistant 的 [内置 Signal Messenger 集成](https://www.home-assistant.io/integrations/signal_messenger/) 仍是发送通知的替代方案。

上游 REST API 由 [bbernhard 及贡献者](https://github.com/bbernhard/signal-cli-rest-api) 开发；本项目将其打包供 Home Assistant 使用。

## AI 辅助

AI 已用于维护和改进此现有附加组件。管理 Web 界面及其支持实现均由 AI 辅助生成。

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
