# Home assistant 插件：fireflyiii

我在空闲时间维护此及其他 Home Assistant 插件：跟踪上游变更、Home Assistant 自身变更以及在真实硬件上进行测试耗时且耗资巨大。我通常会频繁使用我拥有的 110 多个插件中的 5-10 个，因此我经常使用测试机器（并购买一些我自己不使用的测试服务，例如 vpn）来调试和改进这些插件。

如果您使用此插件节省了时间或简化了您的设置，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ffireflyiii%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ffireflyiii%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ffireflyiii%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub 超级审核者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Codes%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有在我仓库上星标我的朋友！要星标，请点击下方图片，然后它将被置于右上角。谢谢！_

[![alexbelgium/hassio-addons 的星标仓库名单](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载量增长](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/fireflyiii/stats.png)

## 关于

["Firefly III"](https://www.firefly-iii.org) 是一个用于管理您个人财务的（自托管）工具。它可以帮助您跟踪支出和收入，让您花得更少，省得更多。
此插件基于 Docker 镜像 https://hub.docker.com/r/fireflyiii/core

## 配置

使用插件的 `env_vars` 选项来传递额外环境变量（名称可以是大写或小写）。详细信息请参阅 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

Web 界面可在 <http://homeassistant:PORT> 或通过侧边栏的 Ingress 访问。
除了以下选项外，配置可通过应用程序 Web UI 完成。

**⚠️ 重要提示**: 在首次启动前更改您的 `APP_KEY`！否则您将无法在不重置数据库的情况下更改它。

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `APP_KEY` | str | `CHANGEME_32_CHARS_EuC5dfn3LAPzeO` | **关键**:32 字符加密密钥 - 首次运行前必须更改！ |
| `CONFIG_LOCATION` | str | `/config/addons_config/fireflyiii/config.yaml` | 附加配置文件的位置 |
| `DB_CONNECTION` | list | `sqlite_internal` | 数据库类型 (sqlite_internal/mariadb_addon/mysql/pgsql) |
| `DB_HOST` | str | | 数据库主机 (用于外部数据库) |
| `DB_PORT` | str | | 数据库端口 (用于外部数据库) |
| `DB_DATABASE` | str | | 数据库名称 (对 mariadb_addon 默认为 `firefly`) |
| `DB_USERNAME` | str | | 数据库用户名 (如果设置，则覆盖 MariaDB 插件服务发现) |
| `DB_PASSWORD` | str | | 数据库密码 (如果设置，则覆盖 MariaDB 插件服务发现) |
| `Updates` | list | | 自动更新时间表 (每小时/每天/每周) |
| `silent` | bool | `true` | 静默模式 - 设置为 false 以获取调试信息 |

### 示例配置

```yaml
APP_KEY: "SomeRandomStringOf32CharsExactly"
CONFIG_LOCATION: "/config/addons_config/fireflyiii/config.yaml"
DB_CONNECTION: "mariadb_addon"
DB_HOST: "core-mariadb"
DB_PORT: "3306"
DB_DATABASE: "firefly"
DB_USERNAME: "firefly"
DB_PASSWORD: "secure_password"
Updates: "weekly"
silent: false
```

### 高级配置

可以使用 config.yaml 文件配置额外环境变量。参见：
- [添加环境变量指南](https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon)
- [完整的 Firefly III 环境变量](https://raw.githubusercontent.com/firefly-iii/firefly-iii/main/.env.example)

## 安全性

`APP_KEY` 选项附带默认值 `CHANGEME_32_CHARS_EuC5dfn3LAPzeO`。此密钥加密敏感数据并签署会话，且默认值为公开值。在存储真实数据之前，请设置您自己的 32 字符密钥，因为稍后更改它会使已经加密的数据无法读取。插件将在默认值仍设置时在其启动日志中打印警告信息。

## 安装

此插件的安装非常简单，与其他插件安装相比没有太大不同。

1. 将我的插件存储库添加到 home assistant 实例中（在 supervisor addons 存储右上角，或如果您已配置我的 HA，请点击下方按钮）
   [![打开您的 Home Assistant 实例并显示带有预填充特定存储库 URL 的添加插件存储库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此插件。
1. 点击 `保存` 按钮以存储您的配置。
1. 将插件选项设置为您的偏好设置
1. 启动插件。
1. 检查插件日志，查看一切是否正常。
1. 打开 Web 界面并调整软件选项

## 支持

在 github 上创建一个问题

## 插图

![插图](https://raw.githubusercontent.com/firefly-iii/firefly-iii/develop/.github/assets/img/imac-complete.png)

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
