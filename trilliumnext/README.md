# Home Assistant 插件：Trillium Next Notes 
Trillium Next Notes 是一款专注于构建大型个人知识库的层次化笔记应用。

_感谢所有人给我的仓库点了 Star！要 Star 它，请点击下方的图片，它将出现在右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 功能特性

* 笔记可以组织成任意深度的树状结构。单独的笔记可以同时位于树中的多个位置（详见 [克隆](https://triliumnext.github.io/Docs/Wiki/cloning-notes)）
* 丰富的所见即所得笔记编辑功能，包括表格、图片以及 [数学公式](https://triliumnext.github.io/Docs/Wiki/text-notes) 支持，并具备 Markdown [自动格式化](https://triliumnext.github.io/Docs/Wiki/text-notes#autoformat)
* 支持编辑 [包含源代码的笔记](https://triliumnext.github.io/Docs/Wiki/code-notes)，包括语法高亮
* 快速便捷的 [笔记间导航](https://triliumnext.github.io/Docs/Wiki/note-navigation)、全文搜索和 [笔记提升](https://triliumnext.github.io/Docs/Wiki/note-hoisting)
* 无缝的 [笔记版本管理](https://triliumnext.github.io/Docs/Wiki/note-revisions)
* 笔记 [属性](https://triliumnext.github.io/Docs/Wiki/attributes) 可用于笔记组织、查询和高级 [脚本](https://triliumnext.github.io/Docs/Wiki/scripts)
* 与自托管同步服务器的 [同步](https://triliumnext.github.io/Docs/Wiki/synchronization)
  * 有 [第三方服务托管同步服务器](https://trilium.cc/paid-hosting)
* [分享](https://triliumnext.github.io/Docs/Wiki/sharing)（发布）笔记到公共互联网
* 基于每笔记颗粒度的强大 [笔记加密](https://triliumnext.github.io/Docs/Wiki/protected-notes)
* 内置 Excalidraw 绘制草图（笔记类型 "canvas"）
* [关系图](https://triliumnext.github.io/Docs/Wiki/relation-map) 和 [链接图](https://triliumnext.github.io/Docs/Wiki/link-map) 用于可视化笔记及其关系
* [脚本](https://triliumnext.github.io/Docs/Wiki/scripts) - 详见 [高级展示](https://triliumnext.github.io/Docs/Wiki/advanced-showcases)
* [REST API](https://triliumnext.github.io/Docs/Wiki/etapi) 用于自动化
* 在易用性和性能上均能良好扩展甚至支持超过 100,000 条笔记
* 针对智能手机和平板电脑优化的触控体验 [移动前端](https://triliumnext.github.io/Docs/Wiki/mobile-frontend)
* [夜色主题](https://triliumnext.github.io/Docs/Wiki/themes)
* [Evernote](https://triliumnext.github.io/Docs/Wiki/evernote-import) 和 [Markdown 导入与导出](https://triliumnext.github.io/Docs/Wiki/markdown)
* [网页剪藏器](https://triliumnext.github.io/Docs/Wiki/web-clipper) 用于轻松保存网页内容

## 安装

1. [添加我的 Hass.io 插件仓库][repository] 到您的 Hass.io 实例。
1. 安装此插件。
1. 点击 `Save` 按钮保存您的配置。
1. 启动插件。它可能会失败，这是正常的
1. ssh 进入您的 Home Assistant 并运行 `chmod 2777 /2effc9b9/trilliumnext`
1. 再次启动插件。
1. 检查插件日志以确认一切正常。
1. 访问您的本地 Home Assistant IP:端口管理端口或入口点。
1. 按照指引操作

```
port : 8000 # 您希望管理接口运行的端口。
```

Web 界面可在 `<your-ip>:port` 或入口点找到。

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
