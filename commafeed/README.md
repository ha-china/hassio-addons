# Home Assistant 插件：CommaFeed

基于 Quarkus 和 React/TypeScript 自托管的 RSS 阅读器，灵感源于 Google Reader。

_感谢为我仓库星标的朋友们！想给我仓库星标，请点击下方的图片，它会被置于右上角。谢谢！_

[![Stargazers repo roster for @jdeath/homeassistant-addons](https://reporoster.com/stars/jdeath/homeassistant-addons)](https://github.com/jdeath/homeassistant-addons/stargazers)

## 关于

本插件使用 [docker 镜像](https://github.com/Athou/commafeed/)。

## 安装

该插件的安装非常简单，与其他任何 Hass.io 插件并无不同。

1. 将 [我的 Hass.io 插件仓库][repository] 添加到您的 Hass.io 实例中。
1. 点击 `Save` 按钮以保存配置。
1. 启动插件。
1. 查看插件日志，以确认一切是否正常。
1. 打开 WebUI 可通过 `<your-ip>:port` 和内网进入。默认用户名/密码为 `admin:admin`
1. 设置将位于 `/addon_configs/2effc9b9_commafeed`

## 配置

您可以选择为该插件使用环境文件。请注意使用 `/commafeed/data` 作为基础路径，该路径将映射到 `/addon_configs/2effc9b9_commafeed`。

UI 中的配置文件位于 `/commafeed/data/config.env`，但您需要创建文件 `addon_configs/2effc9b9_commafeed/config.env`。您需要手动创建此文件，并将其设置为您想要应用的配置项列表，例如：
```
COMMAFEED_USERS_ALLOW_REGISTRATIONS=true
```
```
port : 8082 # 您想要运行的端口
```

WebUI 可访问于 `<your-ip>:port`。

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
