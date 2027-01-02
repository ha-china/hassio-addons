# Omada Controller Stable v6 (HA OS)

This variant is for **Raspberry Pi 5 users running Home Assistant OS**.

## When to use this variant

| Setup | Use |
|---|---|
| Raspberry Pi 5 + Home Assistant OS | **This variant** |
| Raspberry Pi 5 + HA Supervised (Pi OS + Docker) | Omada Stable v6 |
| x86-64 (any HA install) | Omada Stable v6 |
| Older x86-64 without AVX | Omada Stable v6 NO-AVX |

## Why a separate variant?

MongoDB 8.0 (used by the standard Stable v6 image) requires 1 GB-aligned `mmap` regions for its
memory allocator (tcmalloc). HA OS runs add-ons in containers with security restrictions that prevent
these allocations from succeeding, causing MongoDB to crash on startup with:

```
MmapAligned() failed - unable to allocate with tag
FATAL ERROR: Out of memory trying to allocate internal tcmalloc data
```

This variant uses **MongoDB 7.0** (on an Ubuntu 22.04 base), which does not have this requirement
and works correctly inside HA OS containers.

Users running HA Supervised on Raspberry Pi OS are unaffected by this issue and should continue
using the standard Stable v6 add-on to avoid a MongoDB data format compatibility break.

## Configuration

Configuration options are identical to the standard Stable v6 variant. See the
[main README](https://github.com/jkunczik/home-assistant-omada#readme) for details.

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
