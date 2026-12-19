# Home Assistant 附加组件：Samba NAS 2 ![Logo](https://github.com/dianlight/hassio-addons/raw/devrelease/sambanas2/sambanas2/docs/full_logo.png)

下一代附加组件，支持通过 Windows 文件共享将磁盘共享到网络。

![支持 aarch64 架构][aarch64-shield] ![支持 amd64 架构][amd64-shield]

2026.10.1 是 Samba NAS2 的第一个稳定版本，标志着 2026.10 候选版本的结束。

2026.11.0 更新了 SRAT 至 v2026.11.0（兼容 HA 2026.11 的原生 USB 挂载功能），并将 Home Assistant CLI 更新至 v6.0.0。

`srat` 启动脚本现在能正确检测单横杠标志（`-auto-update`、`-ipv4-only`）来自 `srat-server --help` 输出，因此 `auto_update` 和 `disable_ipv6` 选项会被正确传递给 SRAT 二进制文件。

已从图像中移除过期的 `bashio` 缓存，并在启动时清空，因此入口端口和附加组件选项始终来自活跃的 Supervisor。二进制文件自我升级现在支持四分版本号（` YYYY.MM.DD.PATCH `）。

`init-smbd` 启动脚本现在会初始化 bashio 的缓存目录，并且在无法读取 supervisor 主机名时回退到默认主机名，这样 SSL 证书生成不会再在新鲜容器中中止。

## 安装

![动态 JSON 徽章](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Faddons.json&query=%24.1a32f091_sambanas2.total&label=SambaNas2%20安装量&link=https%3A%2F%2Faddonstats.poeschl.xyz%2F%23)
![动态 JSON 徽章](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Faddons.json&query=%24.c9a35110_sambanas2.total&label=SambaNas2%20β%20安装量&link=https%3A%2F%2Faddonstats.poeschl.xyz%2F%23)

## 帮助我！

[![](https://img.shields.io/github/sponsors/dianlight?label=赞助&logo=GitHub)](https://github.com/sponsors/dianlight)

<a href="https://www.buymeacoffee.com/ypKZ2I0"><img src="https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=&slug=ypKZ2I0&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff" /></a>


## 关于

此附加组件允许您通过网络在不同操作系统之间启用文件共享。

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg
[armhf-shield]: https://img.shields.io/badge/armhf-yes-green.svg
[armv7-shield]: https://img.shields.io/badge/armv7-yes-green.svg
[discord]: https://discord.gg/c5DvZ4e
[forum]: https://community.home-assistant.io
[i386-shield]: https://img.shields.io/badge/i386-yes-green.svg
[issue]: https://github.com/dianlight/hassio-addons/issues
[reddit]: https://reddit.com/r/homeassistant
[repository]: https://github.com/dianlight/hassio-addons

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
