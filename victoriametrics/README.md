# Unofficial Home Assistant Add-ons: Victoria Metrics

Victoria Metrics (<https://github.com/VictoriaMetrics/VictoriaMetrics>) bundled
as an Home Assistant add-on.

![aarch64-shield](https://img.shields.io/badge/aarch64-yes-green)
![amd64-shield](https://img.shields.io/badge/amd64-yes-green)
![armv7-shield](https://img.shields.io/badge/armv7-yes-green)
![i386-shield](https://img.shields.io/badge/i386-yes-green)

## Installation

Follow these steps to get the add-on installed on your system:

1. Navigate in your Home Assistant frontend to **Supervisor -> Add-on Store**
1. Add this new repository by URL
   (`https://github.com/bluemaex/home-assistant-addons`)
1. Find the "Unpoller" add-on and click on it.
1. Click on the "INSTALL" button
1. Read the Documentation inside the Addon
1. Adapt your Configuration to your liking
1. Start with long term tracking 👍

## About

VictoriaMetrics is a fast, cost-effective and scalable monitoring solution and
time series database. It's a great choice if you want long term storage for your
HomeAssistant Data and do custom evaluations longer than your default
HomeAssistant Retention.

You can run this addon in two different ways:

### Server

Run an full
[ultra efficent Time Series Database](https://github.com/VictoriaMetrics/VictoriaMetrics#prominent-features)
Server even on low speced computers as the Raspberry PI.

### Agent

This add-on makes it easy to scrape (i.e. fetch) metrics locally, cache them in
a local temporary database, and send them to your centralized Victoria Metrics
Time Series Database Server as soon as is is reachable, thus allowing to have
full data even if the database is down or unreachable at times.

## Final notes

For information on how to configure this addon please refer to the
[Documentation](DOCS.md) inside the addon page

This project is not affiliated with Victoria Metrics, the Victoria Metrics
Maintainer Team, but simply a community effort. Victoria Metrics itself is
distributed under the
[Apache License 2.0](https://github.com/VictoriaMetrics/VictoriaMetrics/blob/master/LICENSE).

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
