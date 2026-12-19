# Home Assistant 附加组件：Chromium

在 Home Assistant 中运行 Chromium 浏览器，以便从您的家用环境中访问本地或外部网站。

![支持 aarch64 架构][aarch64-shield]
![支持 amd64 架构][amd64-shield]

## 关于

Chromium 是一个免费、开源的 Web 浏览器项目，主要由 Google 开发和维护。它是构建 Google Chrome 以及许多其他浏览器的开源代码基础。

此附加组件基于 [Jocelyn Le Sage](https://github.com/jlesage) 的 [docker 镜像](https://github.com/jlesage/docker-chromium)。

非常感谢他为创建和维护这些优秀的容器所做的工作。
他是真正值得 [支持](https://github.com/sponsors/jlesage) 的英雄。

## 与原始容器的差异

为了使 Chromium 配置文件与 Home Assistant 的持久化兼容，Chromium 的配置文件已被重映射到附加组件的 `/data` 卷，下载内容则存储在 `/share/chromium` 文件夹中。此重映射发生在容器初始化期间，因此 Chromium 本身以无特权用户身份运行，并启用了沙箱功能。

## 如何使用

只需安装、启动容器并点击“打开网络界面”。您可以使用“在侧边栏中显示”进行快速访问。即使停止附加组件或重启 Home Assistant 主机，您的操作也会被持久化存储。

## 文件浏览器和终端

基础镜像包含内置的 Web 文件管理器和一个 Web 终端。默认为禁用状态，可以通过附加组件的配置选项卡（`WEB_FILE_MANAGER` 和 `WEB_TERMINAL`）启用它们。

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
