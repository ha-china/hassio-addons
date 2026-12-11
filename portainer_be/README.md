# Home Assistant 附加组件：Portainer Business Edition

我在业余时间维护和提供其他 Home Assistant 附加组件：跟踪上游更改、HA 更改，并在真实硬件上测试需要大量时间（以及一些金钱）。我经常使用我的 110 多个附加组件中的 5-10 个，所以我定期安装测试机器（并购买一些测试服务，如 vpn）来为自己不使用的机器进行故障排除和改进附加组件。

如果这个附加组件能为您节省时间或使您的设置变得更简单，我将非常感激您的支持！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=版本&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_be%2Fconfig.yaml)
![入口点](https://img.shields.io/badge/dynamic/yaml?label=入口点&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_be%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=架构&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_be%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=徽章等级)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=代码库 检查)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=构建者)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/购买咖啡-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/通过 PayPal 捐赠-0070BA?logo=paypal&style=flat&logoColor=white

这是 [Portainer 附加组件](https://github.com/alexbelgium/hassio-addons/tree/master/portainer) 的 **企业版 (Business Edition)** 变体。它分发的是 `portainer/portainer-ee` 构建，而不是社区版。企业版最多支持 3 个节点免费，并在 <https://www.portainer.io/take-3> 注册后获得许可密钥。首次启动时，请在 Web UI 中输入该密钥。没有密钥时，它将运行限时试用。

源自：https://github.com/hassio-addons/addon-portainer
已实施的更改：企业版镜像；更新至最新版本；入口点；SSL；通过附加组件选项设置密码；允许手动覆盖

_感谢所有人给我们的仓库点星！要为其点星，请单击下图，然后它将显示在右上角。感谢！_

[![Star 者仓库名单 @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载量演变](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/portainer_be/stats.png)

## 关于

---

Portainer 是一个开源的轻量级管理 UI，允许您轻松管理您的 Docker 主机或多 Docker swarm 集群。

管理 Docker 从未如此容易。Portainer 提供详细的 Docker 概览，并允许您管理容器、镜像、网络和卷。

## 恢复备份

打开附加组件选项，并将密码设置为“空”。重新启动附加组件，它将允许从备份恢复 Portainer。您需要将备份放在可访问的文件夹中，例如 /share，以便它在附加组件中挂载。

## 警告

Portainer 附加组件非常强大，并且为您提供了对整个系统的几乎完全访问权。虽然该附加组件是经过仔细设计和维护，并以安全为考虑的，但在错误或无经验的使用下，它可能会损坏您的系统。

## 安装

---

此附加组件的安装非常简单，与其他附加组件的安装没有区别。

1. 将我的附加组件仓库添加到您的 Home Assistant 实例中（在 supervisor 附加组件存储顶部右侧，或如果您已配置 HA，请单击下面的按钮）
   [![打开您的 Home Assistant 实例并显示带特定仓库 URL 预填充的“添加附加组件仓库”对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
2. 安装此附加组件。
3. 单击“保存”按钮以存储您的配置。
4. 将附加组件选项设置为您的偏好设置。
5. 启动附加组件。
6. 检查附加组件的日志以查看一切是否正常。
7. 打开 Web UI 并调整软件选项

## 配置

Web UI 可在 <http://homeassistant:port> 或通过您的侧边栏中的入口点找到。默认用户名为“admin"，密码是在附加组件`password` 选项中设置的值（默认`homeassistant`）。

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `ssl` | bool | `false` | 为 Web 界面启用 HTTPS |
| `certfile` | str | `fullchain.pem` | SSL 证书文件（位于 `/ssl/`） |
| `keyfile` | str | `privkey.pem` | SSL 私钥文件（位于 `/ssl/`） |
| `password` | str | `homeassistant` | 管理员密码（最小 12 个字符，留空以恢复备份） |

### 示例配置

```yaml
ssl: true
certfile: "fullchain.pem"
keyfile: "privkey.pem"
password: "your-secure-password-123"
```

### 自定义脚本和环境变量

此附加组件通过 `app_config` 映射支持自定义脚本和环境变量：

- **自定义脚本**：参见 [在附加组件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用附加组件`env_vars` 选项传递额外的环境变量（大小写无关的名称）。有关详细信息，请参阅 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2
- **CSRF_ALLOW_NO_ORIGIN**：默认为 `1`，这允许没有 `Origin` 或 `Sec-Fetch-Site` 标头的登录请求通过 Portainer 的 CSRF 检查。通过 `env_vars` 将其设置为 `0` 以拒绝此类请求。

## 安全

`password` 选项分发默认值 `homeassistant`。Portainer 控制 Docker 守护进程，因此任何能以该密码访问 9000 端口的人都将控制每个容器，并通过它们控制整个主机。在新安装中，请在首次启动之前在附加组件选项中更改它。在现有安装中，在 Portainer 内部更改管理员密码：在那里更改选项将重置 Portainer（旧数据库将被移至 `/share`）。附加组件在默认值仍然设置时在启动日志中打印警告。

## 支持

在 github 上创建问题（issue）

## 插图

---

![插图](https://github.com/hassio-addons/addon-portainer/raw/main/images/screenshot.png)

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
