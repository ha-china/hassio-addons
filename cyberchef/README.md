# Home Assistant 附加组件：CyberChef

CyberChef 是一个简单直观的网络应用程序，可用于在浏览器中执行各种“网络”操作。这些操作包括简单的编码操作（如 XOR 和 Base64）、更复杂的加密操作（如 AES、DES 和 Blowfish）、创建二进制文件和十六进制转储、压缩和解压缩数据、计算哈希值和中值、解析 IPv6 和 X.509、更改字符编码以及更多操作。

该工具旨在使技术和非技术分析师都能够在不涉及复杂工具或算法的情况下以复杂方式处理数据。它是由一位分析师在其 10% 的创新时间内经过多年构思、设计、构建并逐步改进的。

_感谢所有为我仓库星星的人！要星星，请点击下方的图片，它将显示在右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 概述

此附加组件基于 [docker 镜像](https://github.com/gchq/CyberChef)。

## 安装

此附加组件的安装非常简单，与安装任何其他 Hass.io 附加组件有所不同。

1. [将我的 Hass.io 附加组件存储库][repository] 添加到您的 Hass.io 实例中。
1. 安装此附加组件。
1. 点击 `保存` 按钮以保存您的配置文件。
1. 启动附加组件。
1. 检查附加组件的日志以确认一切是否正常。
1. 打开 Web 界面，应可通过 ingress 或 `<your-ip>:port` 访问。

## 配置

```
port : 80 # 您想要运行的端口。
```

Web 界面可以在 `<your-ip>:port` 处找到。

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
