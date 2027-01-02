# Home Assistant Omada Add-On v6

This add-on brings the Omada Controller v6 directly into Home Assistant on 64-bit x86-64 (`amd64` with AVX) and 64-bit ARM (`aarch64` with ARMv8.2+) processors.

## Choosing the Right Variant

- **Raspberry Pi 5 running Home Assistant OS:** Use **Omada Stable v6 (HA OS)** instead (avoids a MongoDB 8.0 tcmalloc crash inside HA OS containers on ARM64).
- **Older x86-64 CPUs without AVX:** Use **Omada Stable v6 NO-AVX** instead.
- **Raspberry Pi 4 / older ARM64 (ARMv8.0):** Version 6 does not work on Raspberry Pi 4 due to MongoDB CPU requirements; use **Omada Stable** (v5) instead.

To upgrade from v5 to v6, back up your v5 configuration via the Omada web UI and restore it into this add-on. See the [main README](https://github.com/jkunczik/home-assistant-omada#readme) for full configuration and upgrade details.

## Contribution

This add-on was originally inspired by Matt Bentley's
[docker-omada-controller](https://github.com/mbentley/docker-omada-controller)
and jkunczik's [home-assistant-omada](https://github.com/jkunczik/home-assistant-omada),
and would not have been possible without their excellent work.
Other than in the original docker omada controller,
this add-on stores all persistent data in the /data directory,
so that it is compatible with Home Assistant.
This Add-On would not be possible without the effort of other people.
Pull requests for version updates or new features are always more than welcome.
Special thanks goes to DraTrav for pushing this Add-On forward!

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
