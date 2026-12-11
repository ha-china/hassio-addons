# Hass.io 补充插件：Tandoor 食谱

我利用业余时间维护此插件及其他 Home Assistant 补充插件：同步上游更改、适配 Home Assistant 更新以及在真实硬件上进行测试需要大量时间（以及部分金钱）。我大约使用 110 个补充插件中的 5-10 个，因此我定期安装测试机器（并为不使用我自己的测试服务，如 vpn）来 troubleshooting 和改进补充插件。

如果此补充插件为您节约了时间或简化了您的设置，我将不胜感激您的支持！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=版本&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ftandoor_recipes%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ftandoor_recipes%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=架构&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Ftandoor_recipes%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=检查代码库)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
![构建器](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=构建器)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有人星标我的仓库！要星标它，请点击下方的图片，然后它将在右上角显示。谢谢！_

[![TandoorRecipes 仓库星标者人员名单](https://raw.githubusercontent.com/TandoorRecipes/recipes/develop/docs/stargazers.svg)](https://github.com/TandoorRecipes/recipes/stargazers)

![下载趋势](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/tandoor_recipes/stats.png)

## 关于

[Tandoor 食谱](https://github.com/TandoorRecipes/recipes) 由 [vabene1111](https://github.com/vabene1111) 制作，旨在用于拥有想要与家人朋友共享的食谱集合，或仅仅以美观有序的方式存储它们的人们。存在基本权限系统，但该应用程序不打算作为公共页面运行。

## 配置

使用补充插件的 `env_vars` 选项传递额外的环境变量（大小写均可）。详情请参见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

Web 界面可在 <http://homeassistant:PORT> 或通过侧边栏使用 Ingress 访问。
配置可以通过应用 Web UI 进行，除了以下选项外。

关于 Ingress 支持，请参见：https://community.home-assistant.io/t/ingress-access-for-tandoor-recipes/717859
完整文档：https://docs.tandoor.dev/install/docker/

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `SECRET_KEY` | str | `YOUR_SECRET_KEY` | **必需**：Django 安全密钥 |
| `ALLOWED_HOSTS` | str | | **必需**：允许访问 Ingress 的 Home Assistant URL（逗号分隔）|
| `DB_TYPE` | list | `sqlite` | 数据库类型（sqlite 或 postgresql_external）|
| `DEBUG` | list | `0` | 调试模式（0=正常，1=调试）|
| `externalfiles_folder` | str | | 外部食谱文件导入文件夹 |
| `POSTGRES_HOST` | str | | PostgreSQL 主机名（postgresql_external 必需） |
| `POSTGRES_PORT` | str | | PostgreSQL 端口（postgresql_external 必需） |
| `POSTGRES_USER` | str | | PostgreSQL 用户名（postgresql_external 必需） |
| `POSTGRES_PASSWORD` | str | | PostgreSQL 密码（postgresql_external 必需） |
| `POSTGRES_DB` | str | | PostgreSQL 数据库名（postgresql_external 必需） |
| `AI_MODEL_NAME` | str | | 用于配置 LLM 使用，支持提供商可在 [此处](https://docs.litellm.ai/docs/providers/) 找到 |
| `AI_API_KEY` | str | | 访问 LLM 的 API 密钥 |
| `AI_RATELIMIT` | str | | LLM 访问速率限制，指定方式见 [DRF 语法](https://www.django-rest-framework.org/api-guide/throttling/) |

### 示例配置

```yaml
SECRET_KEY: "your-very-long-secret-key-here"
ALLOWED_HOSTS: "homeassistant.local,192.168.1.100"
DB_TYPE: "sqlite"
DEBUG: "0"
externalfiles_folder: "/config/addons_config/tandoor_recipes/externalfiles"
# 对于外部 PostgreSQL：
# POSTGRES_HOST: "core-postgres"
# POSTGRES_PORT: "5432"
# POSTGRES_USER: "tandoor"
# POSTGRES_PASSWORD: "secure_password"
# POSTGRES_DB: "tandoor_recipes"
# AI_MODEL_NAME: "anthropic/claude-4"
# AI_API_KEY: "SECRET KEY"
```

## 安装

此补充插件的安装非常简单，与其他 Hass.io 补充插件安装不同。

1. 将我的补充插件仓库添加到您的 Home Assistant 实例（在 supervisor 商店右上角点击添加补充插件仓库，或如果您已配置了 HA，请点击下方按钮）。
   [![打开您的 Home Assistant 实例并显示已预填充具体仓库 URL 的添加补充插件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此补充插件。
1. 点击 `保存` 按钮以存储您的配置。
1. 启动补充插件。
1. 检查补充插件日志以查看是否一切顺利。
1. 仔细按照官方文档将补充插件配置到您的喜好。

## 支持

如果您在安装中遇到问题，请确定检查 GitHub。

## 截图

![image](https://github.com/TandoorRecipes/recipes/raw/develop/docs/preview.png)

[repository]: https://github.com/alexbelgium/hassio-addons

## 外部食谱文件
目录 /config/addons_config/tandoor_recipes/externalfiles 可用于将外部文件导入 Tandoor。您可以将其映射到 Docker 内的 /opt/recipes/externalfiles。
按照此处说明：https://docs.tandoor.dev/features/external_recipes/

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
