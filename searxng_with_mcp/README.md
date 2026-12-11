# Home Assistant 插件：集成 MCP 的 SearXNG

## 介绍

[SearXNG](https://docs.searxng.org/index.html) 是一个免费的互联网元搜索引擎，聚合来自多达 247 个搜索引擎的结果。用户不会被追踪或分析个人档案。此外，SearXNG 还可以配合 Tor 用于网络匿名。

本 Home Assistant 插件改编自 [https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng](https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng)。

此插件包含一个轻量级 MCP（Model Context Protocol）服务器，可为 llama.cpp（或其他任何兼容 MCP 的客户端）提供通过私有 [SearXNG](https://github.com/searxng/searxng) 实例进行的网络搜索功能。

MCP 服务器改编自 [https://github.com/jdeath/mcp-searxng-enhanced](https://github.com/jdeath/mcp-searxng-enhanced)，用于提供 FastMCP IP 端点（此部分由 AI 调整）。MCP 代码托管于 `https://github.com/jdeath/mcp-searxng-enhanced`。

如果您仅需 SearXNG 功能，请使用 @DDanii 插件。

## 配置

配置您的 SearXNG 端口和 MCP 端口。

SearXNG 必须于 `addon_configs/2effc9b9_searxng_with_mcp/settings.yml` 文件中配置。

要使用 MCP 服务器，请在 `settings.yml` 的 `formats` 部分添加 `- json`：

```yaml
formats:
    - html
    - json
```

您通常**不需要**编辑 MCP 服务器位于 `addon_configs/2effc9b9_searxng_with_mcp/ods_config.json` 文件中的设置，但您也可以这样做。服务器/端口/主机不应被修改。

重启插件。

将您的 llama.cpp MCP 服务器指向：`http://IP:MCPPORT/mcp`

在 claude code 中添加 MCP 服务器：`claude mcp add --transport http searxng http://IP:MCPPORT/mcp`

如果您安装了 @Danni Valkey 插件，可以通过在 `settings.yml` 中设置 Valkey URL 来连接它：

```yaml
url: valkey://57fef649-valkey:6379/0
```

为了方便，提供了一个插件配置选项：

```yaml
"set_base_url_for_ingress": true
```

如果启用 `set_base_url_for_ingress`，它将设置 SEARXNG_BASE_URL 环境变量。该变量用于通行器（ingress）访问，并会覆盖 `settings.yml` 中的 `base_url` 变量。

## 自定义

在插件首次运行后，在插件配置文件目录（`addon_configs/2effc9b9_searxng_with_mcp`）中会有一个 `custom.sh` 文件，您可以在其中添加您自己的命令。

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
