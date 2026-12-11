# Home Assistant 附加组件：ArchiveBox

**ArchiveBox 是一个强大的自托管互联网存档解决方案，用于收集、保存和查看您希望离线保存的网站。**

**您可以逐个输入 URL，或定期从浏览器收藏夹或历史记录、RSS 源、Pocket/Pinboard 等书签服务中导入数据。** 有关完整列表，请参阅 <a href="#input-formats">输入格式</a> 部分。

**它会自动保存您输入 URL 的快照，并支持多种格式：** HTML、PDF、PNG 截图、WARC 等，开箱即用。同时会自动提取并保存各种内容（文章文本、音视频、Git 仓库等）。有关完整列表，请参阅 <a href="#output-formats">输出格式</a> 部分。

目标是在您关心的互联网内容因故断线后，能够安心睡眠，因为内容已被自动保存在耐用且易于访问的格式中 **[保留几十年]** (参考 #背景 - 动机)。

_感谢大家给我的仓库点点 Star！要成为 Star 者，请点击下图，则您将成为顶部使用者。Thanks!_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

现在，数据存储在 /addon_configs/2effc9b9_archivebox 中。

## 主要特性

## 安装

该附加组件的安装非常简单，与其他 Hass.io 附加组件的安装方式没有区别。

1. [将我的 Hass.io 附加组件仓库][repository] 添加到您的 Hass.io 实例中。
2. 安装此附加组件。

## 配置

1. 通过 SSH 连接到 homeassistant
2. 输入 "docker ps" 以查找 archivebox 容器的容器 ID
3. 输入 "docker exec -it CONTAINERID /bin/bash"
4. 输入 "su archivebox"
5. 输入 "cd /config/"
6. 输入 "archivebox manage createsuperuser" 并输入信息
7. 输入 "archivebox config --set SAVE_ARCHIVE_DOT_ORG=False" 以设置此处找到的任何额外配置，请访问：https://github.com/ArchiveBox/ArchiveBox/wiki/Configuration
8. 访问 http://localhomeassistantip:8000/ 使用 WebUI。目前 Ingress 无法正常工作
9. 使用书签快捷操作（bookmarklet）或浏览器扩展将链接（或所有活动）发送到 archivebox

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
