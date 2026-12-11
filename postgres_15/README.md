# Home Assistant 插件：Postgres

我利用业余时间维护此及其他 Home Assistant 插件：跟踪上游更改、Home Assistant 更改以及在真实硬件上测试耗费了大量时间（以及一些费用）。我使用的插件大约 5-10 个，远超我拥有的 110 多个插件，因此我定期安装测试机（甚至为自己不使用而购买一些测试服务，如 VPN），以便故障排除和改进插件。

如果您使用此插件节省了时间或使您的设置变得更容易，我将非常感谢您的支持！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![Version](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)
![Arch](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![Builder](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有人给我仓库点星星！点击下方图片点星，它会出现于右上角。谢谢！_

[![Stargazers repo roster for @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![downloads evolution](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/postgres/stats.png)

## 关于

PostgreSQL，通常简称为"Postgres"，是一个注重可扩展性和标准合规性的对象关系数据库管理系统（ORDBMS）。作为数据库服务器，其主要功能是安全地存储数据并遵循最佳实践，并根据其他软件应用程序的请求稍后检索这些数据，这些应用程序可能位于同一台计算机上，也可能位于通过网络（包括互联网）运行的另一台计算机上。它可处理的工作负载范围从小的单机应用到大规模的面向互联网且用户众多的应用。最近版本还提供了数据库本身的复制，以增强安全性和可扩展性。

此插件基于官方镜像：https://hub.docker.com/_/postgres

## 配置

Postgres 端口默认为 5432，并向主机组暴露。
默认用户：`postgres`，密码：由 `POSTGRES_PASSWORD` 设置

### 选项

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `POSTGRES_PASSWORD` | password | `homeassistant` | Postgres 用户的密码 |
| `POSTGRES_USER` | str | | 可选自定义用户名 |
| `POSTGRES_DB` | str | | 可选默认数据库名称 |
| `POSTGRES_INITDB_ARGS` | str | | initdb 的额外参数 |
| `POSTGRES_HOST_AUTH_METHOD` | str | | 主机认证方法 |

### 示例配置

```yaml
POSTGRES_PASSWORD: "your-secure-password"
POSTGRES_USER: "myuser"
POSTGRES_DB: "mydatabase"
POSTGRES_INITDB_ARGS: "--encoding=UTF8 --lc-collate=C --lc-ctype=C"
POSTGRES_HOST_AUTH_METHOD: "md5"
```

更多信息，请查看 [官方的 PostgreSQL 镜像文档](https://hub.docker.com/_/postgres)。

### 自定义脚本和环境变量

此插件通过 `app_config` 映射支持自定义脚本和环境变量：

- **自定义脚本**：请查看 [在插件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用插件的 `env_vars` 选项传递额外的环境变量（名称的大小写均可）。有关详细说明，请访问 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

**配置文件**：要更改 Postgres 设置，请在插件配置文件夹（`/addon_configs/xxx-postgres/`，位于 `database` 文件夹旁边的文件夹）中创建一个名为 `postgresql.override.conf` 的文件，每行包含一个 `setting = value`，然后重启插件。它读取顺序靠后，因此它会覆盖插件的默认值，并且它在更新和升级过程中保持有效。由于 PostgreSQL 不接受某些设置，因此更改后请检查日志，以防止启动失败。

## 自动更新和升级

插件会自动跟踪上游镜像（`ghcr.io/immich-app/postgres`）：新的 Postgres 小版本发布以及新的 VectorChord / pgvector 发布都会作为普通的插件更新出现。

每次启动时，在 Postgres 接受连接之前，插件会准备数据库：

- **扩展** 会被更新为插件提供的版本，并且当 VectorChord 本身发生变化时，VectorChord 索引将在同一事务中重新构建。之后会重启运行的 Immich 插件。

**在更新插件之前对插件进行备份**（Home Assistant 在更新对话框中提供此功能）。扩展更新无法撤销：回退到旧版本的插件需要恢复该备份。

使用该数据库的应用程序的要求：

- Immich：版本 2.5.0 或更高版本（VectorChord 1.x）。pgvecto.rs (`vectors`) 不再提供；Immich 自迁移到 VectorChord 以来就没有使用过它。

此插件停留在 PostgreSQL 15。如需自动升级到更新的 PostgreSQL 主要版本，请使用本仓库的"Postgres 17"插件，它可以接管该数据库的副本。

## 安装

此插件的安装很简单，与其他插件的安装没有区别。

1. 将我的插件仓库添加到您的 Home Assistant 实例中（在监督器的插件商店右上角，或如果您已配置我的 HA 则点击下方的按钮）
   [![打开您的 Home Assistant 实例并显示带有预填充特定仓库 URL 的添加插件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
1. 安装此插件。
1. 点击 `Save` 按钮以保存您的配置。
1. 将插件选项设置为您的偏好设置，至少必须设置 `POSTGRES_PASSWORD`。
1. 启动插件。
1. 检查插件日志以查看一切是否顺利进行。
1. 使用任意 Postgres 客户端进行连接，例如连接到 `homeassistant.local:5432`

## 安全性

`POSTGRES_PASSWORD` 选项带有默认值 `homeassistant`。由于端口 `5432` 已公开，因此网络中知道该端口的任何人都可以成为超级用户，他们可以读取或更改任何数据库并在容器中运行命令（例如使用 `COPY ... FROM PROGRAM`）。在新安装中，请在首次启动之前先在插件选项中更改它。对于现有数据库，该选项本身不会更改存储的密码：请先运行 `ALTER USER <superuser> PASSWORD '...';`，其中 `<superuser>` 是创建集群时使用的角色（`POSTGRES_USER`，默认为 `postgres`；`\du` 列出它），然后在该选项和连接到 Postgres 的插件中设置相同的值。如果仍设置默认值，插件会在启动日志中打印警告。

默认情况下，Postgres 将在您主机系统的本地网络上可供访问。为了提高安全性，您可以禁用此行为，使 Postgres 仅可供 Home Assistant 内的其他插件使用。

1. 配置所有使用 Postgres 的插件，通过内部 DNS 名称 `db21ed7f-postgres:5432` 进行连接。
2. 进入 **设置 → 插件 → Postgres 15 → 配置**，在 **网络** 下，通过清除文本字段移除端口 `5432`。
3. 点击 **Save** 并重启插件。
4. 现在 Postgres 仅可由其他插件访问，不再可从本地网络访问（例如，笔记本电脑、IoT 设备等）。

## 支持

在 github 上创建问题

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
