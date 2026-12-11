# Home assistant 插件：Portainer_agent

我在闲暇时间维护此及其他 Home Assistant 插件：跟踪上游更改、支持 HA 更新以及在真实硬件上测试需要耗费大量时间（以及一些金钱）。我从超过 110 个插件中使用大约 5-10 个，因此我会安装测试机器（并购买一些我自己不常用的测试服务，如 vpn）来调试和改进这些插件。

如果您使用该插件节省时间或使配置更方便，我将不胜感激！

[![Buy me a coffee][donation-badge]](https://www.buymeacoffee.com/alexbelgium)
[![Donate via PayPal][paypal-badge]](https://www.paypal.com/donate/?hosted_button_id=DZFULJZTP3UQA)

## 插件信息

![版本](https://img.shields.io/badge/dynamic/yaml?label=版本&query=%24.version&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_agent%2Fconfig.yaml)
![进入路线](https://img.shields.io/badge/dynamic/yaml?label=进入路线&query=%24.ingress&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_agent%2Fconfig.yaml)
![架构](https://img.shields.io/badge/dynamic/yaml?color=success&label=架构&query=%24.arch&url=https%3A%2F%2Fraw.githubusercontent.com%2Falexbelgium%2Fhassio-addons%2Fmaster%2Fportainer_agent%2Fconfig.yaml)

[![Codacy 徽章](https://app.codacy.com/project/badge/Grade/9c6cf10bdbba45ecb202d7f579b5be0e)](https://www.codacy.com/gh/alexbelgium/hassio-addons/dashboard?utm_source=github.com&utm_medium=referral&utm_content=alexbelgium/hassio-addons&utm_campaign=Badge_Grade)
[![GitHub Super-Linter](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/weekly-supelinter.yaml?label=遍历代码库)](https://github.com/alexbelgium/hassio-addons/actions/workflows/weekly-supelinter.yaml)
[![构建者](https://img.shields.io/github/actions/workflow/status/alexbelgium/hassio-addons/onpush_builder.yaml?label=构建者)](https://github.com/alexbelgium/hassio-addons/actions/workflows/onpush_builder.yaml)

[donation-badge]: https://img.shields.io/badge/Buy%20me%20a%20coffee-%23d32f2f?logo=buy-me-a-coffee&style=flat&logoColor=white
[paypal-badge]: https://img.shields.io/badge/Donate%20via%20PayPal-0070BA?logo=paypal&style=flat&logoColor=white

_感谢 everyone 给我的仓库点星！要给它点星，请点击下面的图片，然后它会显示在右上角。谢谢！_

[![Stargazers 仓库小组件为 @alexbelgium/hassio-addons](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/.github/stars2.svg)](https://github.com/alexbelgium/hassio-addons/stargazers)

![下载演变](https://raw.githubusercontent.com/alexbelgium/hassio-addons/master/portainer_agent/stats.png)

## 关于

---

Portainer Agent 是用于在使用 Docker API 管理 Docker 环境时的一种规避 Docker API 限制的方法。用户对特定资源（容器、网络、卷和镜像）的交互仅限于 Docker API 请求所指向节点上可用的操作。

此容器基于官方 docker 镜像（https://github.com/portainer/agent）并使用 @homecentr 逻辑（https://github.com/homecentr/docker-portainer-agent）进行了修改，以便在 homeassistant 基础镜像中使用。

## 警告

portainer_agent 插件功能强大，几乎可以访问您整个系统。虽然该插件经过精心维护和考虑安全性，但在错误或不熟练的手中使用，它可能会损坏您的系统。

## 安装

---

此插件的安装非常简单，与其他插件的安装方式基本相同。

1. 将我的插件仓库添加到您的 home assistant 实例中（在 supervisor 插件商店中点击右上角，或如果您已配置我的 HA，则点击下方按钮）
   [![打开您的 Home Assistant 实例并显示带有特定仓库 URL 的插件仓库对话框（预填充了特定仓库 URL）。](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Falexbelgium%2Fhassio-addons)
2. 安装此插件。
3. 点击 `保存` 按钮以保存您的配置。
4. 将插件选项设置为您的偏好设置。
5. 启动插件。
6. 查看插件日志以查看一切是否正常运行。
7. 打开 webUI 并调整软件选项。

说明（感谢 @Mincka）：
禁用保护模式，然后从其他 Portainer 集群中添加一个新环境，类型为"Agent"，并填写 HA 的 IP 地址和端口 9001。

![image](https://github.com/alexbelgium/hassio-addons/assets/6184289/f5c5f264-69d0-4d3c-b900-476e21aef05a)

## 配置

使用插件的 `env_vars` 选项传递额外的环境变量（名称可大写或小写）。详见 https://github.com/alexbelgium/hassio-addons/wiki/Add-Environment-variables-to-your-Addon-2 以了解详细信息。

---

主要选项：
```yaml
    "PORTAINER_AGENT_ARGS": 传递给 portainer-agent 可执行文件的命令行参数
```

其他选项：请参阅 https://github.com/portainer/agent#deployment-options

## 支持

在 github 上创建问题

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
