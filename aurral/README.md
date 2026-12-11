# Aurral

[Aurral](https://github.com/lklynet/aurral) 能在你的私有服务器上发现新音乐、获取音乐并播放它。它具备可基于库进行推荐的功能、请求流、播放流以及播放列表导入。

此插件基于 docker 镜像 <https://github.com/lklynet/aurral>

## 配置

| 选项 | 默认值 | 描述 |
| --- | --- | --- |
| `download_folder` | `/share/aurral/downloads` | Aurral 保存下载文件的路径，包括播放流（位于子文件夹中）。该路径可以位于 `/share` 或 `/media` 下。 |

Aurral 的数据存储在 `/addon_configs/xxxxxxxx_aurral/data` 中，或者对于在 3.0.1 版本之前首次安装的版本，直接存储在 `/addon_configs/xxxxxxxx_aurral` 中。请在 `/media` 或 `/share` 下设置库文件夹、只读文件夹及其他路径。

## 升级到 3.0 版本

首先阅读 [Aurral 3.0 更新日志](https://github.com/lklynet/aurral/releases/tag/v3.0.0)。简短说明如下：

- 你的数据保持在原位。
- 首次启动时，Aurral 会将数据库备份为 `aurral.pre-job-queue.db`；如果 Lidarr 管理了你的音乐库，还会备份为 `aurral.pre-lidarr-conversion.db`。这些文件仅用于回滚到 2.x 版本。一旦 3.0 版本对你正常工作，请删除这些文件，以防备份占用过大。
- Lidarr 模式和 Last.fm 功能已移除。Aurral 会在首次启动时接管你的 Lidarr 音乐库。若要再次通过 Lidarr 下载音乐，请在 **设置 > 插件** 中配置 Lidarr 插件。该模式仅下载你请求的整张专辑。单首曲目、播放列表曲目和播放流曲目需要其他下载源，例如内置的 yt-dlp 或 slskd。请参阅 [Lidarr](https://docs.aurral.org/integrations/lidarr/) 文档。

## 安装

1. 将我的插件仓库添加到你的 Home Assistant 实例中（在 supervisor 插件商店中点击右上角，或如果你已配置了我的 Home Assistant 插件，点击下方按钮）：

   [![打开你的 Home Assistant 实例并显示带有预填充特定仓库 URL 的添加插件仓库对话框。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)

2. 安装此插件。
3. 点击 `保存` 按钮以保存图片配置。
4. 将 `download_folder` 选项设置为你首选的路径。
5. 启动插件。
6. 查看插件日志以确认是否一切正常。
7. 打开 Web UI 并完成上机操作。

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
