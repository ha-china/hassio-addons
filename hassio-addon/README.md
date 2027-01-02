# Tunet

A dashboard for Home Assistant with configurable cards, pages and themes.

## Before the first storage update

**Using version 1.25.1 or earlier? Turn off automatic updates for Tunet until you have
saved your profiles.** Do not rely on a newly added breaking-version marker to protect
an already installed version.

The older add-on stores its database inside the container. Home Assistant replaces that
container during an update, and the old database is not included in a normal Home
Assistant backup. The next release fixes storage for future updates, but cannot recover
data from the old container afterwards.

You can preserve your dashboards entirely in the browser:

1. Open **System → Profiles → Export to file** to save your current dashboard first.
2. Load each saved profile you want to keep and export it to a separate file. Each Home
   Assistant user must do this for their own profiles.
3. If you need an older layout from settings history, load and export that layout too.
   These files contain dashboard snapshots, not a complete database or history backup.
4. After updating, import each file and save it as a profile again. Finish by importing
   the current dashboard you exported first.

Your active dashboard remains in the same browser if its site data is retained.
New installations and ordinary Docker Compose installations do not need this step.

Once the add-on uses persistent storage, later updates preserve profiles and settings.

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
