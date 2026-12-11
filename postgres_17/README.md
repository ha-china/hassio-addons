# Home assistant 插件：Postgres

我在业余时间维护此插件及其他 Home Assistant 插件：跟踪上游变更、HA 变更，以及在真实硬件上测试需要大量时间（以及一些费用）。我使用了大约 5-10 个我拥有的 100 多个插件，因此我经常安装测试机器（并购买一些测试服务，如 VPN），以便我不亲自使用它们来排查和美化插件

如果此插件能为您节省时间或使您的设置更轻松，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fpostgres%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![Builder](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢每个人给我仓库点星！请点击下图上的图片点星，它将显示在右上角。谢谢！_

[![Stargazers repo roster for @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载趋势](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/postgres/stats.png)

## 简介

PostgreSQL，通常简称为"Postgres"，是一个注重扩展性和标准合规性的对象关系数据库管理系统 (ORDBMS)。作为数据库服务器，其主要功能是安全地存储数据，并支持最佳实践，然后在其他软件应用程序的请求下稍后检索这些数据，无论这些应用程序是在同一台计算机上还是运行在另一个计算机上并在网络（包括互联网）之中。它可以处理从小型单机应用程序到带有大量并发用户的、大型面向互联网应用程序的工作负载。较新版本还提供了数据库本身的复制功能，用于安全性和可扩展性。

此插件基于官方镜像：https://hub.docker.com/_/postgres

## 配置

Postgres 端口默认为 5432，并暴露到主机网络。

默认用户：`postgres`
密码：`由 POSTGRES_PASSWORD 设置`

您可以配置以下选项：

```yaml
POSTGRES_PASSWORD
POSTGRES_USER
POSTGRES_DB
POSTGRES_INITDB_ARGS
POSTGRES_HOST_AUTH_METHOD
```

更多信息请查看 [基础镜像文档](https://hub.docker.com/_/postgres)。

要更改 PostgreSQL 设置，请在插件配置目录（`/addon_configs/xxx-postgres_latest/`，位于`database`文件夹旁边）创建名为 `postgresql.override.conf` 的文件，每一行包含一个 `setting = value`，然后重启插件。它最后被读取，因此它覆盖插件默认值，并且在更新和升级后保留。如果设置被 PostgreSQL 拒绝接受，它将无法启动：请在更改后检查日志。

### 自定义脚本和环境变量

此插件通过 `app_config` 映射支持自定义脚本和环境变量：

- **自定义脚本**：请参阅 [在插件中运行自定义脚本](https://github.com/alexbelgium/hassio-addons/wiki/Running-custom-scripts-in-Addons)
- **env_vars 选项**：使用插件的 `env_vars` 选项传递额外的环境变量（大写或小写名称）。详情请查看 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

## 自动更新和升级

插件本身遵循上游镜像 (`ghcr.io/immich-app/postgres`)：新的 PostgreSQL 次要版本和新的 VectorChord / pgvector 版本作为普通的插件更新出现。

在每次启动之前，在 PostgreSQL 接受连接之前，插件会准备数据库：

- **扩展** 将更新为插件附带的版本，并且当 VectorChord 本身发生变化时，VectorChord 索引将在同一事务中重建。随后会重启运行的 Immich 插件。
- **来自较旧 PostgreSQL 主要版本** (15) 的数据库将通过 `pg_upgrade` 进行升级。升级将在副本上进行；您的数据库仅在启用了升级副本并检查过之后才会被替换。它需要与数据库本身相当的空闲空间。
  - 成功后，之前的数据库保留在 `database.pg<version>.bak`（在插件配置文件夹中的`database` 旁边），并在升级后的 7 天或更长时间内插件首次启动时删除。您可以更早删除它。
  - 如果失败，您的数据库将保持在当前的 PostgreSQL 主要版本（仅其扩展已更新），然后启动该**先前**主要版本的 PostgreSQL（插件附带它），并在 Home Assistant 中显示通知。如果 `pg_upgrade` 本身失败，其日志将保存在 `database.upgrade_logs` 中，并且将根据插件的下一个版本再次尝试升级，或者如果您删除 `database.upgrade_failed` 文件，则在下次启动时尝试。
  - 如果非常最后一步失败（升级后的数据库无法重命名到其位置），什么都不会启动：此时您的先前数据库在 `database.pg<version>.bak`，而升级后的数据库在 `database.upgrade/new`；下次启动将完成此步骤。
  - 未自动处理：数据库文件夹之外的表空间，以及来自 PostgreSQL 15 的逻辑复制槽（它们不能在 `pg_upgrade` 中存活；请重新同步消费者，例如 PowerSync）。

升级期间，应用程序将断开连接（大约需要复制数据库的时间）。之后，角色、密码、访问规则、端口和主机名将保持不变。

**在更新插件之前备份插件**（Home Assistant 在更新对话框中提供它）。扩展更新无法撤销：回到插件的旧版本需要恢复此备份。

使用此数据库的应用程序的要求：

- Immich：版本 2.5.0 或更新版本（VectorChord 1.x）。`pgvecto.rs` (`vectors`) 不再附带；Immich 自迁移到 VectorChord 以来就没有使用过它。

## 安装

此插件的安装非常简单，与其他插件的安装相比没有不同。

1. 将我的插件仓库添加到您的 Home Assistant 实例中（在 supervisor 插件商店右上角，或者如果您已配置我的 HA，点击下方的按钮）
   [![打开您的 Home Assistant 实例并显示带有特定仓库 URL 预填充的添加插件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
2. 安装此插件。
3. 点击 `Save` 按钮以保存您的配置。
4. 将插件选项设置为您的首选设置，至少需要 `POSTGRES_PASSWORD`。
5. 启动插件。
6. 检查插件日志以查看一切是否正常。
7. 使用任何 PostgreSQL 客户端连接，例如连接到 `homeassistant.local:5432`

从 Postgres 15 插件迁移：

- 停止 Postgres 15 插件
- 使用 Filebrowser 插件将`database`文件夹从 `/addon_configs/xxx-postgres` 复制到 `/addon_configs/xxx-postgres_latest`
- 启动此插件：数据库将根据上述进行自动升级。您的数据将保留在 Postgres 15 插件中，直到您将其删除
- 将应用程序指向此插件：内部主机名从 `db21ed7f-postgres` 更改为 `db21ed7f-postgres-latest`（如果它们使用 `homeassistant.local:5432`，则无需更改）

## 安全

`POSTGRES_PASSWORD` 选项附带默认值 `homeassistant`。由于发布了端口 `5432`，网络上任何知道该端口的人都将成为超级用户，可以读取或更改所有数据库并在容器（例如使用 `COPY ... FROM PROGRAM`）中运行命令。在新安装中，请在首次启动之前在插件选项中更改它。对于现有数据库，该选项本身不会更改存储的密码：首先运行 `ALTER USER <superuser> PASSWORD '...';`，其中 `<superuser>` 是创建集群的角色（`POSTGRES_USER`，默认为 `postgres`；`\du` 列出它），然后将相同的值设置在选项和连接到 Postgres 的插件中。插件在默认设置仍然设定时会在启动日志中打印警告。

默认情况下，PostgreSQL 将可访问您的主机系统的本地网络。为了提高安全性，您可以禁用此行为，使 PostgreSQL 仅可供 Home Assistant 内的其他插件访问。

1. 配置所有使用 PostgreSQL 的插件通过内部 DNS 名称连接：`db21ed7f-postgres-latest:5432`。
2. 前往 **设置 → 插件 → PostgreSQL 17 → 配置**，在 **网络** 下，通过清除文本字段删除端口 `5432`。
3. 点击 **保存** 并重启插件。
4. PostgreSQL 现在仅可访问其他插件，不再可从您的本地网络（如笔记本电脑、IoT 设备等）访问。

## 支持

在 github 创建问题

[仓库]: https://github.com/alexbelgium/hassio-addons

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
