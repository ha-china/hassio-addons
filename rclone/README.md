# Unofficial Home Assistant Add-ons: Rclone

Rclone bundled as an Home Assistant add-on.

## About

Rclone ("rsync for cloud storage") is a command line program to sync files and
directories to and from different cloud storage providers. This add-on can only
be used to sync your Home Assistant files (like snapshots) to a remote.

[Click here for the full Rclone documentation](https://rclone.org/docs/)

## Known issues and limitations

- You will have to manually create a rclone config

### Google Drive Root Folder ID

When creating a Google Drive remote you will have to specify the ID of the root
folder. If you don't specify this value, the sync will fail.

The root folder ID can easily be found after you have ran your `rclone config`
step with `rclone ls [drive]:[path]` (of course replacing `[drive]` and `[path]`
with your remote name and remote path respectively). This ID will than be filled
in, in your `rclone.conf` file.

## Final notes

This project is not affiliated with Rclone, the Rclone Maintainers Team or Nick
Craig-Wood, but simply a community effort. Rclone itself is distributed under
the [MIT License](https://rclone.org/licence/).

Forked from ![https://github.com/alex3305/home-assistant-addons](https://github.com/alex3305/home-assistant-addons)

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
