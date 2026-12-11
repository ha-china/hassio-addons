# Home Assistant 附加组件：Epic Games 免费游戏

我利用业余时间维护此及其他 Home Assistant 附加组件：跟进上游变更、HA 变更，并在真实硬件上进行测试占据了大量时间（甚至需要花费一些费用）。我使用的约 5-10 个附加组件中，超过我拥有的 110 个附加组件的一半。为此，我经常安装测试机器（并购买一些测试服务，如 VPN），以便我自己不使用它们来 troubleshooting 和优化附加组件。

如果您使用此附加组件节省了时间或让设置更简单，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fepicgamesfree%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fepicgamesfree%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fepicgamesfree%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有人给我的仓库点星！请点击下方的图片来给库点星，之后它会出现在右上角。谢谢！_

[![Epic Games 仓库的星星排行榜](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载量增长](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/epicgamesfree/stats.png)

## 概述

[Epic Games Store Weekly Free Games](https://github.com/claabs/epicgames-freegames-node)：自动登录并兑换 Epic Games Store 的宣传免费游戏。支持多账户、2FA、验证码绕过、验证码通知以及计划运行模式。
该附加组件基于 Docker 镜像：https://hub.docker.com/r/charlocharlie/epicgames-freegames

## 配置

附加组件选项暴露了 `env_vars` 字段用于传递额外的环境变量，以及一个 `disable_cron` 开关以停止内置的 cron 服务；其余的应用程序配置均通过 JSON 文件完成。

### 配置文件

配置文件存储在 `/config/addons_config/epicgamesfree/` 目录中：

- **config.json**：主配置文件
- **cookies.json**：认证.Cookie（可选）

如果这些文件不存在，它们将在首次启动时以默认设置创建。

- **env_vars 选项**：使用附加组件的 `env_vars` 选项传递额外的环境变量（支持大写或小写字母）。关于详细信息，请参阅 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

### 基本配置

创建 `/config/addons_config/epicgamesfree/config.json`：

```json
{
  "runOnStartup": true,
  "cronSchedule": "0 */6 * * *",
  "logLevel": "info",
  "webPortalConfig": {
    "baseUrl": "https://epic.example.com"
  },
  "accounts": [
    {
      "email": "your-epic-email@example.com",
      "password": "your-password",
      "totp": "OPTIONAL_2FA_SECRET"
    }
  ],
  "notifiers": [
    {
      "type": "email",
      "smtpHost": "smtp.gmail.com",
      "smtpPort": 587,
      "emailSenderAddress": "notifications@example.com",
      "emailSenderName": "Epic Games Free",
      "emailRecipientAddress": "recipient@example.com",
      "secure": false,
      "auth": {
        "user": "notifications@example.com",
        "pass": "your-app-password"
      }
    }
  ]
}
```

### 配置选项

| 选项 | 类型 | 描述 |
|------|------|------|
| `accounts` | array | Epic Games 账户列表 |
| `cronSchedule` | string | 领取游戏的时间计划（默认：`0 */6 * * *`） |
| `runOnStartup` | boolean | 附加组件启动时运行一次领取循环 |
| `logLevel` | string | 应用程序日志级别 |
| `webPortalConfig.baseUrl` | string | 包含的 Web 门户使用的 Base URL |
| `notifiers` | array | 通知接收方，如邮箱、Discord、Telegram、Apprise 等 |
| `disable_cron` | boolean | 如果使用了外部调度器，则禁用附加组件的 cron 服务 |

### 账户配置

对于 `accounts` 数组中的每个账户：

```yaml
email: account@example.com
password: password
totp: TOTP_SECRET
onlyWeekly: true
```

### 通知方法

#### 电子邮件通知
```yaml
notifications:
  email:
    smtpHost: smtp.gmail.com
    smtpPort: 587
    emailSenderAddress: sender@example.com
    emailRecipientAddress: recipient@example.com
    secure: false
    auth:
      user: sender@example.com
      pass: app-password
```

#### Webhook 通知
```json
{
  "notifiers": [
    {
      "type": "webhook",
      "url": "https://your-webhook-url.com",
      "events": [
        "purchase-success",
        "already-owned"
      ]
    }
  ]
}
```

### 重要说明

- **自动兑换**：由于 Epic Games 改进了自动化检测，自动兑换已不再可行
- **通知系统**：该附加组件现在会通过您首选的通知方式发送兑换链接，而不是自动兑换游戏
- **2FA 支持**：TOTP（基于时间的一次性密码）已支持用于需要双因素身份验证的账户
- **多账户**：您可以配置多个 Epic Games 账户

### Cookie 导入（可选）

您可以导入浏览器 Cookie 以避免登录问题。请在 `/config/addons_config/epicgamesfree/cookies.json` 创建该文件。

关于详细的 Cookie 导入说明，请参阅：https://github.com/claabs/epicgames-freegames-node#cookie-import

### 故障排除

#### 超时错误
请在您的 config.json 中添加以下内容：
```json
{
  "browserNavigationTimeout": 300000
}
```

#### 登录问题
1. 检查凭据是否正确
2. 如果启用了 2FA，请验证 TOTP 配置
3. 考虑导入浏览器 Cookie
4. 查看附加组件日志以获取具体的错误信息

## 安装

该附加组件的安装非常简单，与其他附加组件的安装方式没有区别。

1. 将我的附加组件仓库添加到 Home Assistant 实例中（在 Supervisor 附加组件仓库中点击右上角，或者如果您已配置我的 HA，请点击下方按钮）
   [![打开您的 Home Assistant 实例并以特定仓库 URL 预填充的形式显示添加附加组件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此附加组件。
1. 点击 `Save` 按钮以保存您的配置。
1. 将附加组件选项设置为您的偏好设置。
1. 启动附加组件。
1. 查看附加组件的日志，确认一切是否正常运行。
1. 打开 Web 界面并调整软件选项。

## 支持

### 超时错误

请在您的 config.json 中添加 `"browserNavigationTimeout": 300000,`（https://github.com/alexbelgium/hassio-addons/issues/675#issuecomment-1407675351）

### 其他错误

在 GitHub 上创建一个 Issue。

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
