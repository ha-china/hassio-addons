# Home Assistant 附加组件：Unpackerr

我利用空闲时间维护此及其他 Home Assistant 附加组件：跟进上游变更、适应 Home Assistant 变更以及在真实硬件上进行测试都需要耗费大量时间（和些许金钱）。我使用的附加组件大约为 5-10 个（我总共有超过 110 个），因此我经常安装用于测试的机器（并购买一些我自己不使用的测试服务，如 VPN）来调试和改进这些附加组件。

如果这款附加组件能为您节省时间或让您的设置更简便，我将不胜感激您的支持！

[![购买我一杯咖啡][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![通过 PayPal 捐款][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Funpackerr%2Fconfig.yaml)
![入口](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Funpackerr%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Funpackerr%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=检查代码库)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢大家为我仓库点亮星标！请点击下图中的图片将其点亮，它将会出现在右上角。谢谢！_

[![@alexbelgium/hassio-addons 仓库星标者名单](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载量趋势](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/unpackerr/stats.png)

## 关于

---
作者 GitHub 项目说明：
[unpackerr](https://github.com/unpackerr/unpackerr) 作为守护进程运行在下载主机上。它检查已完成的下载并提取它们，使 Lidarr、Radarr、Readarr、Sonarr 等能够导入它们。在客户机下载文件后，有许多提取并删除文件的选项。

该附加组件基于 Docker 镜像 https://hub.docker.com/r/hotio/unpackerr

## 安装

---

此附加组件的安装非常简单，与其他附加组件的安装方式没有区别。

1. 将我的附加组件仓库添加到您的 Home Assistant 实例（在 Supervisor 附加组件商店中点击右上角，或如果您已配置了我的 HA，请点击下方的按钮）
   [![打开您的 Home Assistant 实例并显示添加附加组件仓库对话框，其中预填了特定仓库 URL。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此附加组件。
1. 点击“保存”按钮以保存您的配置。
1. 将附加组件选项设置为您的偏好设置。
1. 启动附加组件。
1. 检查附加组件的日志，以查看是否一切顺利。
1. 打开 Web 界面并调整软件选项

## 配置

该附加组件没有 Web 界面 —— 它作为后台服务运行。
Unpackerr 会监控已完成的下载并自动提取归档文件。

### 设置步骤

1. 配置您的下载客户端，使其将已完成的下载保存到提取路径
2. 设置监控路径，即提取的文件应放置的位置
3. 配置 ***arr 应用程序以监控监控路径进行导入
4. 启动附加组件并监控日志中的活动

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `PGID` | int | `1000` | 文件权限组 ID |
| `PUID` | int | `1000` | 文件权限用户 ID |
| `TZ` | str | | 时区（例如，`Europe/London`） |
| `extraction_path` | str | `/share/downloads_packed` | 存放下载的归档文件的路径 |
| `watch_path` | str | `/share/downloads_unpacked` | 存放提取文件的路径 |
| `localdisks` | str | | 要挂载的本地驱动器（例如，`sda1,sdb1`）。在驱动器后添加文件夹仅挂载该文件夹，例如 `MYNAS/public` 仅挂载该文件夹，路径为 `/mnt/MYNAS/public`。文件夹挂载需要 2026-09-19 之后的附加组件版本。 |
| `networkdisks` | str | | 要挂载的 SMB 共享（例如，`//SERVER/SHARE`） |
| `cifsusername` | str | | SMB 网络共享用户名 |
| `cifspassword` | str | | SMB 网络共享密码 |
| `cifsdomain` | str | | SMB 网络共享域 |

### 示例配置

```yaml
PGID: 1000
PUID: 1000
TZ: "Europe/London"
extraction_path: "/share/downloads/completed"
watch_path: "/share/downloads/extracted"
localdisks: "sda1,sdb1"
networkdisks: "//192.168.1.100/downloads"
cifsusername: "dluser"
cifspassword: "password123"
cifsdomain: "workgroup"
```

### 与 ***arr 应用程序集成

配置您的应用程序使用适当的路径：
- **下载客户端**：将已完成的下载保存到 `extraction_path`
- **Sonarr/Radarr/Lidarr**：监控 `watch_path` 以进行导入
- **文件结构**：保持一致的文件夹结构

### 挂载驱动器

该附加组件支持挂载本地驱动器和远程 SMB 共享：

- **本地驱动器**：请参阅 [在附加组件中挂载本地驱动器](https://github.com/alexbelgium/hassio-addons/wiki/Mounting-Local-Drives-in-Addons)
- **远程共享**：请参阅 [在附加组件中挂载远程共享](https://github.com/alexbelgium/hassio-addons/wiki/Mounting-remote-shares-in-Addons)

### 自定义脚本和环境变量

该附加组件支持通过 `app_config` 映射执行自定义脚本并注入环境变量：

- **自定义脚本**：请参阅 [在附加组件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用附加组件的 `env_vars` 选项传递额外的环境变量（大小写名称均可）。详情参见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2

在 `/app_configs/db21ed7f_unpackerr/unpackerr.conf` 中，您可以根据此环境变量列表设置所有变量：https://github.com/davidnewhall/unpackerr

## 支持

在 GitHub 上创建问题

[repository]: https://github.com/alexbelgium/hassio-addons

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
