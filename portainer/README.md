# Home Assistant 插件：Portainer

我利用业余时间维护这个及其他 Home Assistant 插件：跟进上游更改、Home Assistant 的更新以及在真实硬件上进行测试耗时很长（而且有些昂贵）。我常用的约 50-100 个插件中占用了 >110 个中的一部分，所以我经常安装测试机器（并购买一些测试服务如 vpn），这些服务我自己并不使用，以便排查问题和改进插件

如果您觉得此插件为您节省了时间或让配置更简单，您的支持将非常感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![Version](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer%2Fconfig.yaml)
![Arch](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![Builder](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

自 Fork 自：https://github.com/hassio-addons/addon-portainer
已实现的更改：更新至最新版本；ingress；ssl；通过插件选项设置密码；允许手动覆盖

_感谢所有人给我的仓库点 Star！点击下图使其点 Star，它将被移至右上角。谢谢！_

[![Stargazers repo roster for @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![downloads evolution](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/portainer/stats.png)

## 关于 Portainer

Portainer 是一个开源的轻量级管理界面，允许您轻松管理您的 Docker 主机 (s) 或 Docker Swarm 集群。

对于管理 Docker 来说，现在从未如此简单。Portainer 提供了详细的 Docker 概览，允许您管理容器、镜像、网络和卷。

## 恢复备份

打开插件选项，将密码设置为"空"。重启插件，它将允许从备份恢复 Portainer。您需要将您的备份放在可访问的文件夹中，如/var/share 中，以便挂载到插件中。

## ⚠ 警告

Portainer 插件功能非常强大，几乎给您整个系统的访问权。虽然此插件是经过仔细规划和安全考虑创建和维护的，但在错误的或不熟练的手中使用，可能会损坏您的系统。

## 安装

---

此插件的安装非常直接，与其他插件的安装没有什么不同。

1. 将我的插件存储库添加到您的 Home Assistant 实例（在 supervisor 插件存储器的右上角，或如果您已配置我的 HA 则点击下载下面的按钮）
   [![打开您的 Home Assistant 实例并显示带有特定存储库 URL 前填充的添加插槽存储库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
2. 安装此插件。
3. 点击 `保存` 按钮以存储您的配置。
4. 将插件选项设置为您的偏好设置。
5. 启动插件。
6. 检查插件日志，确认一切是否顺利。
7. 打开 Web UI 并调整软件选项。

## 配置

Web UI 可通过 <http://homeassistant:portainer> 访问，或在使用 Ingress 时通过侧边栏访问。
默认用户名为 "admin"，密码在启动日志中描述。

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|------|------|---------|------|
| `ssl` | bool | `false` | 为 Web 界面启用 HTTPS |
| `certfile` | str | `fullchain.pem` | SSL 证书文件（位于 `/ssl/` 中） |
| `keyfile` | str | `privkey.pem` | SSL 私钥文件（位于 `/ssl/` 中） |
| `password` | str | `homeassistant` | 管理员密码（最小 12 个字符，留空以恢复备份） |

### 示例配置

```yaml
ssl: true
certfile: "fullchain.pem"
keyfile: "privkey.pem"
password: "your-secure-password-123"
```

### 自定义脚本和环境变量

此插件支持通过 `app_config` 映射使用自定义脚本和环境变量：

- **自定义脚本**：参见 [在插件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用插件的 `env_vars` 选项传递额外的环境变量（名称为大写或小写）。详情参见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2
- **CSRF_ALLOW_NO_ORIGIN**：默认为 `1`，允许没有 `Origin` 或`Sec-Fetch-Site` header 的登录请求通过 Portainer 的 CSRF 检查。通过 `env_vars` 将其设置为 `0` 以拒绝它们。

## 安全

`password` 选项随默认值 `homeassistant` 一起运行。Portainer 控制 Docker 守护进程，因此任何能够访问 9000 端口且使用此密码的人都将获得对每个容器的控制权，并通过它们获得对整个主机的控制权。在新安装中，在首次开始之前，请在插件选项中更改它。在现有安装中，请在 Portainer 内部更改管理员密码：更改此选项会重置 Portainer（旧数据库将移至 `/share`）中的该选项。当默认值仍然设置时，插件会在其启动日志中打印警告。

## 支持

在 github 上创建问题。

## 插图

---

![illustration](https://github.com/hassio-addons/addon-portainer/raw/main/images/screenshot.png)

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
