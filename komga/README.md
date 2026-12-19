# Home Assistant 扩展：Komga

免费且开源的漫画/漫画书媒体服务器。

[Komga](https://komga.org) 会整理您的漫画、漫画书、BD、杂志和电子书，通过网页阅读器提供给它们，并向第三方阅读器（Tachiyomi/Mihon、Panels、Chunky、ComicVerse 等）暴露 OPDS、Kobo 同步和 REST API。

## 关于

- 从任何浏览器中浏览和阅读 CBZ、CBR、PDF 和 EPUB 文件
- 导入元数据，编辑系列/书籍，构建收藏集和阅读列表
- 多用户支持，包含针对每个用户的库限制和年龄评级
- 支持 OPDS v1/v2、Kobo 同步以及文档化的 REST API

## 安装

1. 将此仓库添加到 Home Assistant。
2. 安装 **Komga** 扩展。
3. 启动扩展并从侧边栏（入口）打开它，或在端口 `25600` 上的 `http://homeassistant:25600/komga` 访问。
4. 当网页界面要求时，创建初始用户账户。
5. 添加指向您漫画的库，例如 `/media/comics` 或 `/share/comics`。

首次启动需要比普通启动更长的时间：Komga 是一款 JVM 应用，会在首次启动时建立其数据库和搜索索引。

## 配置

| 选项 | 描述 |
|--------|-------------|
| `PUID` / `PGID` | 应用于扩展配置目录的所有权。默认为 `0` (根)。 |
| `TZ` | 时区，例如 `Europe/Paris`。 |
| `localdisks` | 要挂载的本地磁盘，例如 `sda1` 或磁盘标签。在驱动器后添加文件夹以仅挂载该文件夹，例如 `MYNAS/public` 仅挂载该文件夹，位于 `/mnt/MYNAS/public`。文件夹挂载需要 2026-09-19 之后发布的扩展版本。 |
| `networkdisks` | 要挂载的 SMB 共享，例如 `//192.168.1.2/comics`。挂载在 `/mnt` 下。 |
| `cifsusername` / `cifspassword` / `cifsdomain` | SMB 共享的凭据。 |
| `smbv1` | 允许旧版 SMBv1 协议。 |
| `env_vars` | 传递给 Komga 的额外环境变量。参见 [wiki](https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2)。 |

大多数 Komga 设置可以通过 `env_vars` 使用上游命名进行传递，参见 [Komga 配置选项](https://komga.org/docs/installation/configuration/)。常见的一种是：

- `JAVA_TOOL_OPTIONS` = `-Xmx1g` —— 在小机器上限制 JVM 堆内存。

`SERVER_SERVLET_CONTEXTPATH` 和 `SERVER_PORT` 被扩展保留：入口建立在 `/komga` 路径和 25600 端口周围，覆盖其中任何一个会破坏侧边栏面板。

## 入口和 URL

Komga 从 `/komga` 子路径提供服务，以便它可以在 Home Assistant 入口后面工作：

- 从 Home Assistant 侧边栏：入口，无需额外设置
- 直接访问：`http://homeassistant:25600/komga`

外部客户端——OPDS 阅读器、Kobo 同步、Tachiyomi/Mihon、Panels——必须使用直接 `http://homeassistant:25600/komga` URL。入口基于浏览器会话，因此这些客户端无法通过它进行认证。

## 数据

Komga 的数据库、日志和搜索索引位于扩展内部的 `/config` 目录中，Home Assistant 将此映射到此扩展自身的配置目录——`/addon_configs/<repository_id>_komga`，可使用 Filebrowser 扩展浏览。它们会在扩展更新时保留。库保留在您放置的位置，位于 `/media`、`/share` 或挂载磁盘上。

## 支持

- [Komga 上游项目](https://github.com/gotson/komga)
- [扩展仓库问题](https://github.com/alexbelgium/hassio-addons/issues)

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
