# Home assistant add-on: Trillium
Trilium Notes 是一款专注于构建大型个人知识库的分层级记事应用。

_感谢所有为我仓库星标的人！想要星标它，请点击下方的图片，它将显示在右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 功能特性

* 笔记可以排列成任意深度的树状结构。单条笔记可以放置在树状结构中的多个位置（参见 [克隆](https://github.com/zadam/trilium/wiki/Cloning-notes) 笔记）
* 拥有丰富的所见即所得笔记编辑功能，包括表格、图片和带有 markdown [自动格式化](https://github.com/zadam/trilium/wiki/Text-notes#autoformat) 的 [数学公式](https://github.com/zadam/trilium/wiki/Text-notes#math-support)
* 支持编辑 [包含源代码的笔记](https://github.com/zadam/trilium/wiki/Code-notes)，包括语法高亮
* 快速且易于 [在笔记之间导航](https://github.com/zadam/trilium/wiki/Note-navigation)，支持全文搜索和 [笔记提升](https://github.com/zadam/trilium/wiki/Note-hoisting)
* 无缝的 [笔记版本管理](https://github.com/zadam/trilium/wiki/Note-revisions)
* 笔记 [属性](https://github.com/zadam/trilium/wiki/Attributes) 可用于笔记组织、查询和高级 [脚本](https://github.com/zadam/trilium/wiki/Scripts)
* 与自托管同步服务器的 [同步](https://github.com/zadam/trilium/wiki/Synchronization)
  * 有一个 [第三方服务用于托管同步服务器](https://trilium.cc/paid-hosting)
* [共享](https://github.com/zadam/trilium/wiki/Sharing)（发布）笔记到公共互联网
* 使用每笔记精度的强大 [笔记加密](https://github.com/zadam/trilium/wiki/Protected-notes)
* 使用内置的 Excalidraw 进行草绘图表（笔记类型 "canvas"）
* [关系图](https://github.com/zadam/trilium/wiki/Relation-map) 和 [链接图](https://github.com/zadam/trilium/wiki/Link-map) 用于可视化笔记及其关系
* [脚本](https://github.com/zadam/trilium/wiki/Scripts) - 参见 [高级展示](https://github.com/zadam/trilium/wiki/Advanced-showcases)
* [REST API](https://github.com/zadam/trilium/wiki/ETAPI) 用于自动化
* 在可用性和性能方面均能良好扩展，支持超过 100,000 条笔记
* 为智能手机和平板电脑优化的触摸屏 [移动前端](https://github.com/zadam/trilium/wiki/Mobile-frontend)
* [暗色主题](https://github.com/zadam/trilium/wiki/Themes)
* [Evernote](https://github.com/zadam/trilium/wiki/Evernote-import) 和 [Markdown 导入与导出](https://github.com/zadam/trilium/wiki/Markdown)
* [网页收藏工具](https://github.com/zadam/trilium/wiki/Web-clipper) 便于保存网页内容

## 安装

1. [将我的 Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例。
1. 安装此附加组件。
1. 点击 `Save` 按钮以保存配置。
1. 在您的 homeassistant 上创建 `/share/trillium/` 目录。
1. 通过 ssh 连接到您的 home assistant 并运行 `chmod 2777 /share/trillium`
1. 启动附加组件。
1. 查看附加组件日志，确认一切正常。
1. 访问您的本地 homeassistant IP 地址和端口管理的端口或网关。
1. 按照指示操作

```
port : 8000 # 您希望运行的管理界面端口。
```

Webui 可在 `<your-ip>:port` 或网关处访问。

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
