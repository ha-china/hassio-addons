# Home assistant 附加组件：HRConvert2

- 支持转换 445 种不同的文件格式。
- 自托管，安装在家庭服务器上！
- 所有转换均在您的本地服务器上执行。
- 对 PDF 和图像进行光学字符识别（OCR）。
- 可在使用 ClamAV 时自动在后台扫描文件以查找病毒。
- 允许用户按需使用 ClamAV 或 [zelon88/scanCore](https://github.com/zelon88/scanCore) 扫描文件以查找病毒。
- 允许用户生成用于共享文件的临时链接。
- 极简的拖放界面。
- 每个用户拥有自己独立的临时临时目录！
- 用户可通过在 URL 末尾附加语言代码在下：`?language=en` 在 13 种语言之间切换。
- （若正确实施）对于面向公众的环境足够安全。
- 无需数据库。无需 Cookie。无需缓存文件。
- 可与其他流行的软件（如 WordPress）干净地安装在一起。
- 不建立外部连接。
- 所有 JS 均本地安装，没有庞大的框架，没有分析功能，也没有 Google 字体。
- 没有任何跟踪功能。
- 配置文件中包含 4 种配色方案。
- 代码库在多年中保持开源、安全、高效且紧凑。

图像大小为 2 GB，安装需要花费大量时间，请耐心等待。

_感谢所有星标我的仓库的朋友们！要星标它，请点击下面的图像，它就会被显示在右上角。感谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

此附加组件使用该 [docker 镜像](https://github.com/5etools-mirror-2/5etools-mirror-2.github.io)。

## 安装

此附加组件的安装非常简单，与安装任何其他 Hass.io 附加组件相比并无不同。

1. [将我的 Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例。
2. 安装此附加组件。2 GB 图像下载需要一定时间。
3. 点击 `保存` 按钮以保存您的配置。
4. 启动附加组件。
5. 查看附加组件的日志以确认是否一切正常。
6. 打开 Web 界面应可通过 `<your-ip>:port` 访问。

## 配置

```
port : 8080 #您想要运行的端口。
```

Web 界面可在 `<your-ip>:port` 处访问。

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
