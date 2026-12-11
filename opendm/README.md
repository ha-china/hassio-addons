# Home Assistant 插件：开放地下城大师

## 描述
Open Dungeon Master（开放地下城大师）在您的本地机器上运行一个带有 AI 地下城主（DM）的多玩家（及单人）Dungeons & Dragons 5e 战役系统。叙述者将由您已有的 AI 担任：本地模型（llama.cpp、Ollama、LM Studio、vLLM）、API 密钥（OpenAI、OpenRouter 或任何兼容 OpenAI 的端点），或是您已付费订阅的 CLI 代理（Claude Code、Codex、opencode、Grok Build），后者将独立于订阅进行叙述，无需传递 API 密钥。模型是富有创造性的大脑和叙述者；一组后端服务器端引擎将为玩家和地下城主分别执行 D& D 5e 规则。叙述者永远不拥有数值：骰子结果、生命值、法术位、状态异常和死亡进度条均由后端计算和限制，模型仅通过服务器验证的工具修改游戏状态。

来自：https://github.com/Lebbitheplow/open-dungeon-master

感谢所有为我仓库点星的人！要为其点星，请点击下方图片，它将出现在右上角。谢谢！

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)


## 安装

此插件的安装非常直接，与其他任何 Hass.io 插件的安装方式没有显著区别。

1. [将我的 Hass.io 插件仓库][repository] 添加到您的 Hass.io 实例中。
1. 安装此插件。
1. 点击 `Save` 按钮以保存您的配置。
1. 启动插件。它会失败，这没关系。
1. 访问 `/addon-configs/2effc9b9_opendm`。
1. 创建并编辑 `/addon-configs/2effc9b9_opendm/env.server`，添加以下行：
	`DB_ENCRYPTION_KEY=58979662b0146318a9c4d8bd3bda1b65e7ccfeae5896f9ddaebeec17ebd32ddf`

	这是一个示例值，请运行以下命令替换为随机密钥：
	`openssl rand -hex 32`
1. 再次运行插件，检查日志并获取设置代码。
1. 通过 IP:3005 登录，使用日志中的设置代码创建第一个用户（该用户将是管理员）。
1. 您必须手动安装内容包。
1. 通过 SSH 登录您的 Home Assistant。
1. `docker ps`
1. 找到正在运行的容器并登录。
1. `docker exec -it CONTAINERID /bin/bash`
1. 执行 `node scripts/import-open5e.mjs`，然后输入 `exit`。
1. 重启插件。
1. 然后设置 AI 并开始游戏。

语音合成（Voice）和文字转语音（TTS）将不会工作（我尚未弄清楚 Home Assistant 的这部分内容）。
[repository]: https://github.com/jdeath/homeassistant-addons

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
