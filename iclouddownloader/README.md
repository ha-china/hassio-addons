# Home assistant add-on: iCloud Downloader

1. Install Addon
1. Run Addon, it will fail, but will create the directory we need for the next step
1. Copy iclouddownloader.sh from this repo into /addon_configs/2effc9b9_iclouddownloader
1. Edit the command with your username,password, and location you want to download files
1. You should be able to add multiple accounts by copying the account block, but get 1 account working first! All but the last account should have a & ending the line, or the addon will quit after 1 hour
1. Review all the possible commands here and setup as you like: https://pypi.org/project/icloudpd/1.12.0/
1. You can mount an smb/nfs share in Home Assistant Settings->System->Storage to the media directory and point to that location. Location will be /media/ShareName/ with any directory structure under that you wish, where sharename is what you named the share in homeassistant
1. Run/restart the Addon, it will fail again. (Do not hit stop on the addon)
1. Option 1: Go to your homeassistantIP:8080 (or other port you configured) and enter the 2FA code. Ingress does not work
1. Option 1: It should now download your photos
1. Option 2: In next hour, log into home assistant via SSH (you must set protection mode to false in ssh addon)
1. Option 2: run 'docker exec -it addon_2effc9b9_iclouddownloader /config/iclouddownloader.sh authorize'
1. Option 2: Enter the 2fa code that shows on your iPhone (you will need to repeat this reauthentication step every 2 months)
1. Option 2: Hit Control-C or exit out of terminal
1. Option 2: Restart addon one last time and it should start downloading photos.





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
