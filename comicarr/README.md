# Home Assistant Shell 插件：Comicarr

具有现代 React UI 的自动化漫画书和漫画下载器及图书馆管理器。

[Comicarr](https://comicarr.com) 是 Mylar3 的一个分支版本，基于 React 前端和 FastAPI 后端重新构建。你添加系列后，它会监控新卷的发布，将内容发送到下载客户端，为其添加标签并归档到图书馆中。

## 关于

- 追踪漫画系列和漫画，并在发布时抓取新卷
- 与 SABnzbd、NZBGet、blackhole 和 torrent 客户端兼容
- 采用 ComicVine 和 Metron 元数据，并自动添加标签
- 支持从现有 Mylar3 安装进行一键迁移
- 提供供第三方阅读器的 OPDS  feeds

## 安装

1. 将此仓库添加到 Home Assistant。
2. 安装 **Comicarr** 插件。
3. 启动插件并从侧边栏（ingress）打开它，或在端口 `8090` 的 `http://homeassistant:8090` 上访问。
4. 当网页界面要求时，完成首次运行设置。
5. 将 Comicarr 的图书馆和下载文件夹指向持久化位置，例如 `/media/comics` 和 `/share/downloads`。

首次启动会比平时慢：数据库迁移操作将在冷 SQLite 数据库上运行。

## 配置

| 选项 | 描述 |
|--------|-------------|
| `PUID` / `PGID` | 应用于插件配置目录的所有权。默认为 `0`（root）。在更改前请查看下方的注释。 |
| `TZ` | 时区，例如 `Europe/Paris`。 |
| `localdisks` | 本地挂载磁盘，例如 `sda1` 或磁盘标签。在驱动器后附加文件夹以仅挂载该文件夹，例如 `MYNAS/public` 仅挂载该文件夹，路径为 `/mnt/MYNAS/public`。文件夹挂载需要 2026-09-19 之后发布的插件版本。 |
| `networkdisks` | 要挂载的 SMB 共享，例如 `//192.168.1.2/comics`。挂载路径在 `/mnt` 下。 |
| `cifsusername` / `cifspassword` / `cifsdomain` | SMB 共享的凭据。 |
| `smbv1` | 允许旧的 SMBv1 协议。 |
| `env_vars` | 传递给 Comicarr 的额外环境变量。参见 [Wiki](https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2)。 |

`COMICARR_LOG_LEVEL` (`0`, `1` 或 `2`) 是一个有用的 `env_vars` 条目：它在每次重启时覆盖 Settings 中选择的日志详细程度。

使用默认的 `PUID`/`PGID` 为 `0`，Comicarr 以 root 运行，这使得它能够向 Home Assistant 拥有所有权的 `/media` 和 `/share` 目录写入数据。将 `PUID` 设置为其他值会将启动交给上游入口点，该入口点会创建匹配的权限并降低权限——此时图书馆和下载文件夹必须对该用户可写。将现有安装从 `0` 切换到非特权 ID 后，已写入 `/config/comicarr` 的文件仍属于 root ；你需要手动更改所有者，否则 Comicarr 在首次写入其配置或数据库时会失败。

网页界面端口固定为 `8090`。更改 **Settings → Interface → port** 没有任何效果：插件在启动时强制使用 `8090`，因为 ingress 和健康检查都是基于该端口构建的。

## Ingress 和 URL

Comicarr 没有 url-base 设置，因此插件捆绑了一个 nginx 反向代理，该代理会将服务 HTML、JavaScript 和 CSS 中的绝对 `/assets`、`/api` 和 `/cache` URL 重写为 ingress 路径，并替换上游的 `X-Frame-Options: DENY` 和 `frame-ancestors 'none'` 头等头信息，否则面板将显示空白。

有两点值得注意：

- 客户端路由器不了解 ingress 前缀。它会在加载后不久将面板地址重写为 `/`。由于每个请求 URL 都被重写为绝对 ingress 路径，所有功能正常运行；但重新加载面板帧本身（而不是从侧边栏重新打开）会显示 Home Assistant 而不是 Comicarr。
- 应用程序中有两个地方使用 `window.location` 而不是路由：完成首次运行设置，以及仪表板打开时会话过期。这两项都会使面板失效；从侧边栏重新打开 Comicarr 可恢复。

外部客户端——特别是 OPDS 阅读器——必须使用直接 `http://homeassistant:8090` 的 URL。ingress 基于浏览器会话，因此这些客户端无法通过其进行身份验证。

不要在内设置中在 Comicarr 内部启用 HTTPS：插件的代理在 `127.0.0.1` 上使用纯 HTTP 与其通信，启用 HTTPS 会导致 ingress 停止工作。

## 数据

Comicarr 的 `config.ini`、数据库、日志和封面缓存位于插件内的 `/config/comicarr`，Home Assistant 将其映射到该插件自身的配置目录——`/addon_configs/<repository_id>_comicarr`，可通过 Filebrowser 插件查看。这些内容会保留在插件更新中。这与上游的 `./config:/config` 容器卷布局相同，因此现有安装可以按原样复制进去。

漫画和下载文件夹**不**存储在那里。将它们指向 `/media`、`/share` 或已挂载的磁盘。上游 Docker 镜像使用的 `/comics`、`/manga` 和 `/downloads` 路径在 Home Assistant 中不持久化——请勿使用它们。

## 支持

- [Comicarr 上游项目](https://github.com/frankieramirez/comicarr)
- [插件仓库问题](https://github.com/alexbelgium/hassio-addons/issues)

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
