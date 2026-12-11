# Home Assistant 附加组件：Thunderbird

_将 Thunderbird 作为邮件客户端运行在 Home Assistant 内，以便从家庭访问您的邮箱。_

![支持 aarch64 架构][aarch64-shield]
![支持 amd64 架构][amd64-shield]

## 关于

Thunderbird 是由 Mozilla Foundation 子公司 MZLA Technologies Corporation 开发的一款免费且开源的电子邮件、日历和聊天客户端。

本附加组件基于 [Jocelyn Le Sage](https://github.com/jlesage)[docker 镜像](https://github.com/jlesage/docker-thunderbird)。

衷心感谢他为创建并维护这些优秀的容器所付出的一大功。他需要被支持的才是真正的英雄，可以访问 [赞助页面](https://github.com/sponsors/jlesage)。

## 与原始容器的区别

为了实现与 Home Assistant 持久化的兼容性，Thunderbird 配置文件（电子邮件帐户、本地文件夹、设置）被重映射到附加组件的 `/data` 卷，并提供一个指向 `/share/thunderbird` 的 `downloads` 文件夹用于保存附件。重映射发生在容器初始化期间，因此 Thunderbird 本身作为无特权用户运行。

## 如何使用

只需安装，启动容器并点击“打开 Web UI"。您可以使用“显示在侧边栏”以便快速访问。您对 Thunderbird 所做的所有操作都会被持久化存储，即使您停止该附加组件或重启 Home Assistant 主机。

为了将附件保存到其他附加组件和主机都能访问的位置，请使用 `downloads` 文件夹（它映射到 `/share/thunderbird`）。

## 文件浏览器和终端

底层镜像包含一个集成的 Web 文件管理器和一个 Web 终端。两者默认处于禁用状态，可以在附加组件的“配置”选项卡中启用（`WEB_FILE_MANAGER` 和 `WEB_TERMINAL`）。

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg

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
