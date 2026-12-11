# Home Assistant 附加组件：Guacamole

我利用业余时间维护此及其他 Home Assistant 附加组件：跟进上游变更、适配 HA 变更以及在真实硬件上进行测试耗费了大量时间（以及一些金钱）。我使用了超过 110 个附加组件中的 5-10 个，因此我定期安装测试机器（并购买一些测试服务，如 VPN），这些机器我自己不使用，以便用于排查问题和改进附加组件。

如果您使用此附加组件节省了时间或使您的设置更加便捷，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![Version](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fguacamole%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fguacamole%2Fconfig.yaml)
![Arch](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fguacamole%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![Builder](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有人给我的仓库点星！要收藏它，请点击下方的图片，然后它会出现在右上角。谢谢！_

[![Stargazers repo roster for @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![downloads evolution](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/guacamole/stats.png)

## 简介

[Apache Guacamole](https://guacamole.apache.org/) 是一个无客户端的远程桌面网关，支持 VNC、RDP 和 SSH 等标准协议。它提供了一个 Web 界面，无需用户设备上的任何客户端软件即可访问远程系统。Guacamole 充当代理，在基于 Web 的前端和实际的远程桌面协议之间进行转换。

此附加组件结合了 Guacamole 服务器（guacd）和 Web 应用程序组件，并集成了 PostgreSQL 数据库以存储连接配置和用户管理。该解决方案提供一个完整的远程桌面网关，可安全地从任何地方通过 Web 浏览器访问计算机和服务器。

此附加组件基于以下 Docker 镜像：https://github.com/abesnier/docker-guacamole

## 配置

Web 界面可以通过 `<your-ip>:8080` 访问，或在侧边栏中使用 Ingress 访问。

默认用户名为 `guacadmin`，密码为 `guacadmin`。强烈建议首次登录后立即更改此密码。

### 选项

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `EXTENSIONS` | str | `auth-totp` | 要启用 Guacamole 扩展（例如，`auth-totp`、`history-recording-storage`） |
| `recording_search_path` | str | `/config/recordings` | 添加到 `guacamole.properties` 中的目录，作为历史录音存储扩展使用的 `recording-search-path` |
| `login_with_ha_user` | bool | `false` | 通过 Ingress 使用您的 Home Assistant 用户名登录，而不是始终使用 `guacadmin`（需要 `auth-header` 扩展） |
| `TZ` | str | | 时区（例如，`Europe/London`） |

### 示例配置

```yaml
EXTENSIONS: "auth-totp,history-recording-storage"
recording_search_path: "/config/recordings"
TZ: "Europe/London"
```

### Home Assistant 单点登录

设置 `EXTENSIONS: "auth-header"` 和 `login_with_ha_user: true`，然后为每个需要访问的 Home Assistant 用户名创建一个 Guacamole 用户。After 设置，Ingress 将以他们的 Home Assistant 用户身份（而不是始终使用 `guacadmin`）登录每个人。如果 Home Assistant 用户没有匹配的 Guacamole 账户，则显示普通登录表单。

注意事项：

- 该选项通过默认标头 `REMOTE_USER` 向 `auth-header` 扩展提供馈送。如果您之前在 `/config/guacamole.properties` 中添加了 `http-auth-header:` 行，请将其删除，或者扩展将一直读取您命名的标头，而此选项将不起作用。
- 坚持使用 ASCII 用户名。带重音字符或非拉丁字符必须能够适应 nginx、Tomcat 和 Java 而没有商定的编码，且它们无法保证与 Guacamole 账户匹配。

> [!WARNING]
> **安全风险：带发布端口的 `auth-header`。** Guacamole 的头部认证信任发送 `REMOTE_USER` 标头的任何人，端口 `8080/tcp`（主机端口默认 `4822`）直接通向 Guacamole，绕过 Ingress 代理。当启用 `auth-header` 时，任何能够访问该端口的人都可以发送该标头并以任何用户身份登录，包括 `guacadmin`。该附加组件在这种情况下会在其启动日志中打印 `SECURITY RISK` 警告。请在附加组件的网络设置中清除端口，仅使用 Ingress，或移除 `auth-header`。

### 数据库设置

该附加组件自动配置一个 PostgreSQL 数据库以存储 Guacamole 配置、用户和连接。数据库文件存储在 `/config/postgres` 中，并在首次启动时自动创建。

> [!IMPORTANT]
> **在升级到 1.6.0.2 或更高版本之前，请备份附加组件。** 数据库将从 PostgreSQL 13 升级到 18，旧版本的附加组件无法读取升级后的数据库：回退意味着需要恢复该备份。

该数据库使用 PostgreSQL 18。旧版本附加组件的数据库（PostgreSQL 13）将在首次启动时原地升级，通过上游镜像完成（[详情](https://github.com/abesnier/docker-guacamole/blob/master/UPGRADE.md)）：

- 升级期间会下载 PostgreSQL 13 服务器，因此首次启动需要网络连接，且时间比平时更长。运行期间请勿停止附加组件。
- 仅当 `pg_upgrade` 和完整重新索引成功后，升级后的数据库才替换 `/config/postgres`。以前的数据库保留在 `/config/postgres.pg13.bak` 中；当一切正常后即可删除它。升级日志位于 `/config/pg_upgrade_logs`。
- 如果升级失败，`/config/postgres` 保持不变，但附加组件无法使用它，直到升级成功为止：修复日志中显示的故障原因并重新启动附加组件。

### 自定义脚本和环境变量

此附加组件通过 `app_config` 映射支持自定义脚本和环境变量：

- **自定义脚本**：请参阅 [在附加组件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用附加组件的 `env_vars` 选项传递额外的环境变量（大小写字母均可）。详见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2 了解详情。

## 安装

此附加组件的安装非常简单，与安装任何其他 Hass.io 附加组件没有不同。

1. 将我的附加组件仓库添加到您的 Home Assistant 实例中（在监管器附加组件存储右上角，或如果您已配置我的 HA，则点击下方的按钮）
   [![打开您的 Home Assistant 实例并显示带有特定仓库 URL 预填充的添加附加组件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此附加组件。
1. 点击 `保存` 按钮以存储您的配置。
1. 启动附加组件。
1. 检查附加组件日志，查看一切是否顺利。
1. 进入 Web 界面并使用默认凭据（`guacadmin`/`guacadmin`）登录。
1. 出于安全起见，立即更改默认密码。
1. 通过 Guacamole Web 界面配置您的远程连接。

## 设置

安装并完成首次登录后：

1. **更改默认密码**：进入 设置 → 用户 → guacadmin 并更改密码
2. **创建连接**：使用 Web 界面为远程系统添加 RDP、VNC 或 SSH 连接
3. **配置扩展**：如果使用 TOTP 认证，请在用户设置中配置
4. **用户管理**：创建附加用户并按照需要分配连接权限

## 支持

在 [GitHub][repository] 上创建问题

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
