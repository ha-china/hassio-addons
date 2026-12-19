# 🎙️ 语音助手（适用于 Home Assistant，ESPHome 协议）

这是一个可以把 Home Assistant 主机变成语音助手 / 语音卫星的加载项。
基于上游 [`OHF-Voice/linux-voice-assistant`](https://github.com/OHF-Voice/linux-voice-assistant) `v2.2.1` 运行时，通过 ESPHome 卫星协议与 Home Assistant 通信，安装后会被 ESPHome 集成**自动发现**。

> 本加载项采用官方 [OHF-Voice/apps `assist_satellite`](https://github.com/OHF-Voice/apps/tree/main/assist_satellite) 的容器结构（s6-overlay + bashio），构建并分发**自有镜像**（阿里云仓库），不依赖上游镜像分发。

## 🖥️ 支持平台

- Linux aarch64 和 x86_64
- 需要有单独的音箱麦克风接到物理机上（虚拟机的话需要把 USB / 音频设备直通给虚拟机）
- 麦克风建议支持 `16kHz mono`，否则语音识别效果可能明显变差
- 需要 Home Assistant `2026.3.0` 及以上版本

## ✨ 功能特性

- 📢 支持语音播报（公告）与连续对话
- ⏲️ 支持本地定时器（可在仪表盘上停止）
- 🎵 支持媒体播放器与音乐 ducking（说话时自动压低音乐音量）
- 🔗 支持 Sendspin 桥接（配合 Local Audio 播放器）
- 🔊 支持双唤醒词 / 双助手、思考音、继续对话提示音
- 🔘 支持外接按键 / LED（Peripheral WebSocket API，按压缩放音量等）
- 🧠 唤醒词支持 microwakeword 与 openwakeword 模型，可下载 / 自定义
- ⚙️ 偏好设置（音量等）自动持久化

## 🚀 快速开始

1. 在 Home Assistant 中安装并启动本加载项。
2. 加载项会被 ESPHome 集成自动发现；如未发现，可在 ESPHome 集成中手动输入加载项 IP（注意 `127.0.0.1` / `localhost` 不可用）。
3. 首次启动建议打开 `debug_logging` 选项，日志中会列出所有可用的音频输入/输出设备，便于填写 `audio_input_device` / `audio_output_device`。
4. 配置唤醒词、语音管线后即可开始对话。

## ⬆️ 从旧版（v1.x）升级

自 `2026.12.13` 起，加载项迁移到上游 2.x 架构，配置项有变化：

- 配置项由 kebab-case（如 `audio-input-device`）更名为 snake_case（如 `audio_input_device`）。
- **首次启动时会自动迁移**以下旧配置，无需重新设置：`name`、`port`、`audio-input-device`、`audio-output-device`、`mic-volume`、`continue-conversation-delay`、`timer-max-ring-seconds`、`enable-thinking-sound`、`wake-model`、`stop-model`。
- 其余旧配置项（`audio-input-channels`、`enable-output-only`、`network-interface`、`host`、`debug` 等）在新架构中已无对应功能，升级后需按新配置项重新调整。
- 唤醒词模型目录结构更新（详见 [DOCS.md](DOCS.md)），自定义唤醒词请放到 `/share/voice-assistant/wakewords/custom/` 下。

## ⚙️ 配置说明

完整配置项说明见 [DOCS.md](DOCS.md)。

## 🙏 致谢

- [OHF-Voice/linux-voice-assistant](https://github.com/OHF-Voice/linux-voice-assistant)
- [OHF-Voice/apps](https://github.com/OHF-Voice/apps)



## 📱 关注我

扫描下面二维码，关注我。有需要可以随时给我留言：

<img src="https://gitee.com/desmond_GT/hassio-addons/raw/main/WeChat_QRCode.png" width="50%" /> 📲

## ☕ 赞助支持

如果您觉得我花费大量时间维护这个库对您有帮助，欢迎请我喝杯奶茶，您的支持将是我持续改进的动力！

<div style="display: flex; justify-content: space-between;">
  <img src="https://gitee.com/desmond_GT/hassio-addons/raw/main/1_readme/Ali_Pay.jpg" height="350px" />
  <img src="https://gitee.com/desmond_GT/hassio-addons/raw/main/1_readme/WeChat_Pay.jpg" height="350px" />
</div> 💖

感谢您的支持与鼓励！
