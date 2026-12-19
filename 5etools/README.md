# Home Assistant 附加组件：5etools

一套专为《龙与地下城》第五版（D&D 5e）玩家和地下 GM 设计的基于浏览器的工具套件。此处发布的下载截取自 5etools GitHub。jdeath 的仓库中未托管或发布任何图片或内容。由于 Home Assistant 附加组件创建者并不使用此工具，因此不提供支持。托管的图片版本可能滞后于 5etools 网站的最新版本。图片大小为 4 GB，安装时间较长，请耐心等待。

_感谢所有为我仓库点个星的朋友！要将其点亮，请点击下图，它将出现在右上角。谢谢！_

[![@jdeath/homeassistant-addons 仓库的星标人名单](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 简介

此附加组件使用的 [Docker 镜像](https://github.com/5etools-mirror-2/5etools-mirror-2.github.io)。

## 安装

此附加组件的安装非常直接，与其他 Hass.io 附加组件的安装方式并无不同。

1. [将我的 Hass.io 附加组件仓库][repository] 添加到你的 Hass.io 实例中。
1. 安装此附加组件。4 GB 镜像的下载速度较慢。
1. 点击 `保存` 按钮以存储配置。
1. 启动附加组件。
1. 检查附加组件的日志，确认一切正常。
1. 通过入口（ingress）或 `<你的 IP 地址>:端口号` 打开 Web 界面。

## 配置

```
port : 8080 # 你希望运行的端口号。
```

Web 界面可通过 `<你的 IP 地址>:端口号` 访问。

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
