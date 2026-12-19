# Home Assistant 附加组件：BedrockServerManager

Bedrock Server Manager 是一款专为轻松安装、管理和维护 Minecraft Bedrock 专用服务器而设计的全面 Python 服务器。

_感谢所有为我的仓库星标的朋友们！点击右上角的图像即可为我星标。感谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

此附加组件使用了 [docker 镜像](https://github.com/DMedina559/bedrock-server-manager)。

## 安装

此附加组件的安装非常简单，与其他任何 Hass.io 附加组件的安装方式相似。

1. [将我的 Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例中。
1. 点击 `保存` 按钮以保存您的配置。
1. 启动附加组件。
1. 查看附加组件的日志以确认一切是否正常运行。
1. 使用您的端口（默认为 11325）连接到本地 Home Assistant IP。
1. 配置将从 /addon_configs/ 2effc9b9_bedrockservermanager 中获取。
1. 该文件夹在 bedrock-server-manager 的文档中将位于 /root/ 下。

```
port : 11325 #您要运行的端口。
```

Web 界面可访问于 `<您的-ip>:端口`。

反向代理功能部分可用。它将不会显示实时“监控标签”或其他 WebSocket 调用。但是，基本管理功能是可用的。您需要亲自访问 ip:端口以获全功能体验。
[repository]: https://github.com/jdeath/homeassistant-addons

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
