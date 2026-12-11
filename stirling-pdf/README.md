# Home assistant 附加组件：Stirling-pdf

这是一个基于 Docker 的强大本地托管 Web 版 PDF 处理工具。它 enables 您可以对 PDF 文件执行各种操作，包括拆分、合并、转换、重组、添加图片、旋转、压缩等。这个本地托管的 Web 应用程序已经演进为一个功能全面的功能集合，满足您所有的 PDF 需求。

Stirling PDF 不会出于记录或跟踪目的发起任何外部调用。

所有文件和 PDF 要么仅存在于客户端，要么仅在任务执行期间驻留在服务器内存中，要么仅临时驻留在文件中以执行任务。用户下载的任何文件在此时间点已从服务器中删除。

占用不少内存。

_感谢所有人给我的 repo 点赞！要点赞请点击下图，然后它将被置于右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

此附加组件使用 [docker 镜像](https://github.com/Stirling-Tools/Stirling-PDF)。

## 安装

此附加组件的安装相当简单，与安装任何其他的 Hass.io 附加组件并无不同。

1. [添加我的 Hass.io 附加组件仓库][repository] 到您的 Hass.io 实例。
1. 安装此附加组件。该镜像大小为 750 MB，下载可能需要一段时间。
1. 点击 `保存` 按钮以存储您的配置。
1. 启动附加组件。
1. 检查附加组件的日志以确认一切顺利。
1. 打开 WebUI 可以通过 <your-ip>:port 访问。
1. 设置位于 /addon_configs/2effc9b9_stirling-pdf
1. 停止附加组件，编辑 settings.yaml 文件以更改您需要的一切

## 配置

```
port : 8080 #您想要运行的端口号。
```

Webui 可位于 `<your-ip>:port`。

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
