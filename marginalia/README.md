# Home assistant 附加组件：Marginalia

Marginalia 是一个自托管工具，用于与他人合作创作的大型长篇小说，借助大型语言模型（LLM）。您编写故事的每一部分指令，由模型撰写正文，而 Marginalia 则协助其有序进行：分支故事、世界观设定、将长篇内容控制在模型上下文内的摘要，以及塑造风格的提示设置。

它在您的浏览器中运行——作为您和好友的小型服务器（Docker），或作为安装在您自己计算机上的桌面应用程序——并且支持与任何兼容 OpenAI 的 API 协同工作：OpenAI、OpenRouter、LiteLLM、llama.cpp、LM Studio、Ollama、vLLM 以及其他服务。

手册位于 **[enerccio.github.io/Marginalia](https://enerccio.github.io/Marginalia)**，并提供日语、法语、西班牙语、德语、韩语、意大利语和中文版本（语言链接位于手册顶部工具栏；应用内帮助助手也会以您的界面语言读取文档）。

_感谢所有为我的仓库点星的朋友！要点星，请点击下方的图片，它将被置顶。感谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

该附加组件使用 [docker 镜像](https://github.com/5etools-mirror-2/5etools-mirror-2.github.io)。

## 安装

此附加组件的安装非常简单，与安装任何其他 Hass.io 附加组件相比并无不同。

1. 将我的 [Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例中。
2. 安装此附加组件。大镜像下载时间较长。
3. 点击 `Save` 按钮以保存配置。
4. 启动附加组件。
5. 检查附加组件的日志，查看是否一切正常。
6. 通过 `<your-ip>:port` 打开 WebUI。

## 配置

```
port : 8080 # 您希望运行的端口。
```

WebUI 可通过 `<your-ip>:port` 访问。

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
