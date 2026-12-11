# Home Assistant 附加组件：Elasticsearch 服务器

我利用业余时间维护此及其他 Home Assistant 附加组件：跟踪上游更改、适配 HA 变更以及在真实硬件上进行测试需要大量时间（以及部分资金）。我使用了 10 多个附加组件（超过 110 个中的），所以我定期安装测试机器（并购买一些测试服务，如 vpn，虽然我自己不使用）来排查问题和改进附加组件。

如果这个附加组件为您节省了时间或使设置变得更加简单，您的支持将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 附加组件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=Version&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Felasticsearch%2Fconfig.yaml)
![Ingress](https://img.shields.io/badge/dynamic/yaml?label=Ingress&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Felasticsearch%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=Arch&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Felasticsearch%2Fconfig.yaml)

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=Lint%20code%20base)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=Builder)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢所有给我 starred 的兄弟姐妹！要给我 starred，请点击下面的图片，它就会显示在右上角。感谢！_

[![Alexbelgium/hassio-addons 星号仓库队列](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载量演进](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/elasticsearch/stats.png)

## 关于

---

[Elasticsearch](https://github.com/elastic/elasticsearch) 是 [Elastic Stack](https://www.elastic.co/fr/products/) 核心的分布式、RESTful 搜索和分析引擎。您可以使用 Elasticsearch 存储、搜索和管理以下数据：

- 日志
- 指标
- 搜索后端
- 应用程序监控
- 端点安全
- ...以及更多！

要了解 Elasticsearch 的功能和特性，请访问他们的 [产品页面](https://www.elastic.co/fr/elasticsearch/) 。

在此，此附加组件用于提供可以在其他需要它的附加组件中调用的单机节点。

## 安装

---

此附加组件的安装非常简单，与其他附加组件没有不同。

1. 将我的附加组件仓库添加到您的 Home Assistant 实例中（在 supervisor 附加组件商店右上角，或者如果您已配置我的 HA，请点击下面的按钮）[![打开您的 Home Assistant 实例并显示预填充具体仓库 URL 的添加附加组件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
2. 安装此附加组件。
3. 点击 `保存` 按钮以存储您的配置。
4. 将附加组件选项设置为您的偏好设置。
5. 启动附加组件。
6. 查看附加组件的日志以确认一切是否正常。

## 配置

Elasticsearch 以单机集群运行，可通过 <http://homeassistant:9200> 访问。
此附加组件没有 Web 界面——它为其他应用程序提供 API 端点。

### API 端点

- **HTTP API**：端口 9200 用于 REST API 调用
- **传输**：端口 9300 用于集群内部通信

### 选项

附加组件界面中不可用任何配置选项。Elasticsearch 针对单机操作进行了预配置：
- 内存分配：1GB 堆内存 (ES_JAVA_OPTS，见 [减少内存使用](#reducing-memory-use))
- 发现类型：单机
- 内存锁定：启用
- Tini 子重新：启用

### 使用示例

使用以下方式连接其他应用程序到 Elasticsearch：
- URL：`http://homeassistant:9200`
- 不需要身份验证（仅限本地网络）

### 集成示例

- **Nextcloud**：配置全文搜索应用程序以使用此 Elasticsearch 实例
- **Home Assistant**：与 Elasticsearch 组件配合使用用于发布事件

### 环境变量

使用附加组件的 `env_vars` 选项传递额外的环境变量（名称为大写或小写）。详见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2。

Elasticsearch 设置可以通过名为 `ES_SETTING_<带有下划线的设置名>` 的变量来设置；例如 `ES_SETTING_XPACK_SECURITY_ENABLED` 映射到 `xpack.security.enabled`。

### 减少内存使用

Elasticsearch 在启动时保留其整个堆内存（默认为 1 GB）。对于具有轻负载的小主机，请通过在 `env_vars` 中将其减半：

```yaml
env_vars:
  - name: ES_JAVA_OPTS
    value: "-Xms512M -Xmx512M"
```

保持两个值相等。较小的堆内存可能导致大型查询或重型索引失败，出现 `circuit_breaking_exception` 或内存不足错误；移除该条目以恢复到 1 GB。不要将其设置为空值：Elasticsearch 将自动根据容器可用的内存大小其堆内存。

### 安全性

为了保留先前版本的纯 HTTP 行为（并与 Home Assistant Elasticsearch 集成保持兼容），`xpack.security.enabled` 默认为 `false`。要启用 Elasticsearch 安全性，请在 `env_vars` 中添加 `ES_SETTING_XPACK_SECURITY_ENABLED` 并将值设为 `true`。

由于附加组件使用主机网络，安全性禁用时 Elasticsearch 可以在主机的每个网络接口上无需身份验证即可访问：网络中的任何人都可以读取、更改和删除所有索引数据。通过防火墙限制访问，或如上所述启用安全性。当安全性未启用时，附加组件会在其启动日志中打印警告。

## 从 7.x 升级到 8.x

升级到 Elasticsearch 8.x 是自动的且是 **单向的**：

1. 在更新之前对附加组件进行 Home Assistant 备份。
2. 更新附加组件并启动它。Elasticsearch 在首次启动时会在位置上就地升级现有索引——这可能需要很长时间，特别是对于大型数据集；**不要**在首次启动期间停止附加组件。
3. 先前捆绑的配置目录已归档到 `/data/config.bak-<旧版本>`；重新应用到新配置的任何自定义设置。

Elasticsearch 不支持向下降级——请还原备份。

## 与 HA 集成

组件：https://community.home-assistant.io/t/elasticsearch-component-publish-home-assistant-events-to-elasticsearch/66877

## 支持

在 github 上创建一个问题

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
