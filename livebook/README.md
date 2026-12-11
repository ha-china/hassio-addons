# Home assistant 附加组件：Livebook

Livebook 是一个用于编写交互式和合作代码笔记本的 Web 应用程序。

_感谢所有星标我的仓库！点击下方图片星标它，它将出现在右上角。非常感谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

此附加组件使用 [Docker 镜像](https://github.com/livebook-dev/livebook)。

## 安装

该附加组件的安装非常 straightforward（简单），与安装任何其他 Hass.io 附加组件相比没有区别。

1. [将我的 Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例中。
2. 点击 `保存` 按钮以存储您的配置。
3. 启动附加组件。
4. 检查附加组件的日志，以确认一切正常。
5. 打开 WebUI 应可通过 <your-ip>:port 访问。
6. 数据将位于 `/addon_configs/2effc9b9_livebook`。

## 配置

```
port : 8080 # 您想要运行的端口。
```

WebUI 可在 `<your-ip>:port` 下找到。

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
