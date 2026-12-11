# Home assistant 添加包：ytptube

yt-dlp 的 Web GUI，支持播放列表和频道（https://github.com/arabcoders/ytptube）。

_感谢所有为我的仓库点赞的人！要点赞它，请点击下方的图片，它将显示在右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

此添加包基于 [docker 镜像](https://github.com/arabcoders/ytptube)。

# YTPTube 功能特性。

* 支持多下载。
* 随机漂亮的背景。`可以禁用或修改来源`。
* 可以处理直播流。
* 调度器，可以在指定时间自动下载频道或播放列表到队列中。
* 根据选择的事件向目标发送通知。
* 支持每链接 `cli 选项` 和 `cookies`。
* 支持多个 URL 的队列，逗号分隔。
* 预设系统，复用常用的 yt-dlp 选项。
* 简单的文件浏览器。`默认禁用`。
* 内置视频播放器，**支持侧边栏外部字幕**。
* 新增 `POST /api/history` 端点，允许同时发送一个或多个链接。
* 新增 `GET /api/history/add?url=http://..` 端点，允许通过 GET 请求添加单个项目。
* 现代化的前端 UI。
* 数据库使用 SQLite。
* 支持基本认证。
* 支持 curl_cffi，详见 [yt-dlp 文档](https://github.com/yt-dlp/yt-dlp?tab=readme-ov-file#impersonation)。
* 支持技术人员的 WebUI 基本模式屏蔽，对非技术用户隐藏大多数普通功能。
* 容器内置工具：curl-cffi、ffmpeg、ffprobe、aria2、rtmpdump、mkvtoolsnix、mp4box。
* 自动 upcoming 直播流重新入队（自动重新排入队列的）。
* 根据自定义定义的条件应用 `yt-dlp` 选项。
* 自定义浏览器扩展、书签栏和 iOS 快捷指令，将链接发送到 YTPTube 实例。

## 安装

此添加包的安装需要额外步骤。

1. [添加我的 Hass.io 添加包仓库][repository] 到您的 Hass.io 实例。
1. 安装此添加包。
1. 点击 `保存 (Save)` 按钮以存储您的配置。
1. 下载目录默认为 /share/ytptube，可以更改为 share 中的任何其他位置。
1. 启动添加包。它将失败。
1. 进入 home assistant 并输入 `chown hassio /addon_configs/2effc9b9_ytptube`
1. 再次启动添加包。它将失败。
1. 再次进入 home assistant 并输入 `chown hassio /share/ytptube` 或如果您更改了它，请输入下载目录。
1. 启动添加包。
1. 检查添加包的日志以查看一切是否正常。
1. 通过 <your-ip>:port 打开 WebUI。Ingress 不工作。
1. 点击 "Rebuild" 将拉取最新的 yt-dlp，即使 YTPTube 没有更新也是如此。
## 配置

```
port : 8081 #您想运行的端口。
```

Webui 位于 `<your-ip>:port`。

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
