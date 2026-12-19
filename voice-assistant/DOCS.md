# 语音助手

通过 [Assist](https://www.home-assistant.io/voice_control/) 语音助手，把 Home Assistant 主机变成一台语音卫星：使用本地 USB 麦克风进行语音识别，使用音箱进行播报。本加载项基于 [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) 运行时，使用 [ESPHome](https://esphome.io/) 卫星协议，会被 Home Assistant 的 ESPHome 集成自动发现。

> [!NOTE]
> **Home Assistant OS 运行在虚拟机里？**
> 必须先把麦克风和音箱从宿主机直通给虚拟机，加载项才能使用它们。具体方法取决于你的虚拟化平台，请查阅其 USB / 音频设备直通文档。

## 使用方法

加载项安装并启动后，会被 Home Assistant 的 ESPHome 集成自动发现。如果没有自动发现，可以手动添加：

[![在你的 Home Assistant 实例中开始配置新集成。](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=esphome)

然后输入加载项的 IP 地址（注意 `127.0.0.1` 和 `localhost` 暂不可用）。

## 配置项说明

### 基础

| 选项 | 说明 |
|------|------|
| `name` | 语音助手在 Home Assistant 中显示的名称；留空时根据设备 MAC 地址自动生成 |
| `port` | ESPHome 卫星服务监听的 TCP 端口（默认：`6053`） |
| `debug_logging` | 输出详细调试日志（排查音频设备时建议开启） |
| `enable_colored_debug` | 按严重级别给调试日志着色（开启后同时启用调试日志） |

### 音频

| 选项 | 说明 |
|------|------|
| `audio_input_device` | 麦克风输入的声卡名称或编号；留空使用系统默认麦克风。开启调试日志可列出可用设备 |
| `audio_input_block_size` | 音频输入块大小，单位为采样数（默认：`1024`） |
| `audio_output_device` | mpv 播放声音使用的输出设备；留空使用系统默认输出 |
| `music_output_device` | 仅用于音乐 / 媒体播放的 mpv 输出设备；留空时与 `audio_output_device` 相同 |
| `mic_volume` | 麦克风输入音量（倍率，`1.0` = 100%） |
| `mic_noise_suppression` | 麦克风噪声抑制等级（0-4，默认：`0`） |
| `mic_auto_gain` | 麦克风自动增益等级（0-31，默认：`0`） |

### 唤醒词与对话

| 选项 | 说明 |
|------|------|
| `wake_word` | 触发助手的唤醒词模型文件名（默认：`okay_nabu`）。可用模型包括加载项内置、从 Home Assistant 下载以及自定义模型 |
| `wake_word_2` | 第二个助手使用的唤醒词模型文件名；留空使用默认值 |
| `voice_pipeline` | 启动时选择的语音管线：`standard` 或 `beta`；留空保持已保存的选择（也可在运行时从 Home Assistant 切换） |
| `stop_word` | 停止监听 / 播报的唤醒词（默认：`stop`） |
| `refractory_seconds` | 两次唤醒之间的最短间隔秒数，防止误触发（默认：`2.0`） |
| `continue_conversation_delay` | 连续对话时打开麦克风的延迟秒数（默认：`0.5`） |
| `listen_during_wake_sound` | 唤醒提示音尚未播完时就开始监听（默认关闭） |

### 提示音

| 选项 | 说明 |
|------|------|
| `enable_thinking_sound` | 助手"思考"时播放处理提示音（也可在运行时从设备页面开关） |
| `enable_continue_conversation_sound` | 助手打开麦克风继续对话时播放提示音 |
| `wakeup_sound` | 检测到唤醒词时播放的声音文件路径 |
| `processing_sound` | 助手处理时播放的声音（默认：`/usr/src/sounds/processing.wav`） |
| `timer_sound` | 定时器结束时播放的声音（默认：`/usr/src/sounds/timer_finished.flac`） |
| `timer_max_ring_seconds` | 定时器响铃的最长秒数 |
| `mute_sound` / `unmute_sound` | 麦克风静音 / 取消静音时播放的声音 |
| `pipeline_ended_sound` | 语音管线结束且无响应时（如未检测到语音）播放的声音 |
| `button_double_press_sound` / `button_triple_press_sound` / `button_long_press_sound` | 按键双击 / 三击 / 长按时播放的声音 |

### 音乐压低（Ducking）

| 选项 | 说明 |
|------|------|
| `mpv_player_duck_mode` | 助手说话、播报公告或定时器响铃时，卫星自身音乐的处理方式：`duck` 压低音量（默认），`pause` 暂停并在结束后恢复 |
| `enable_sendspin_bridge` | 控制旁侧运行的 Sendspin 播放器（例如 Local Audio 加载项），在助手活跃时压低其音量（默认：开启；未发现 Sendspin 播放器时无效果） |
| `sendspin_control_dir` | Sendspin 播放器 `control.sock` 所在目录（默认：`/run/sendspin-cli/socket`）。若无 socket，会自动探测 Local Audio 加载项 |
| `sendspin_player_duck_mode` | Sendspin 播放器的压低方式：`pulse` 将其 PulseAudio 流降到 50%（默认，需要播放器经 Home Assistant 音频系统播放）；`duck` 压低播放器及其 Sendspin 组的音量；`stop` 停止播放器并在结束后重启 |

### 外设（Peripheral API）

外接 LED / 按键硬件可通过 WebSocket API 控制。

| 选项 | 说明 |
|------|------|
| `peripheral_host` | Peripheral WebSocket API 的监听地址（默认：`0.0.0.0`） |
| `peripheral_port` | Peripheral WebSocket API 监听的 TCP 端口（默认：`6055`） |
| `peripheral_volume_step` | 每次按按键调整的音量步进，介于 0.0 与 1.0 之间（默认：`0.05`） |
| `disable_peripheral_api` | 完全关闭 Peripheral API（不使用外接 LED / 按键硬件时可开启） |

### 网络

| 选项 | 说明 |
|------|------|
| `enable_zeroconf` | 通过 mDNS 在网络中宣告卫星（默认：开启）。不想让卫星打开 mDNS 端口时可关闭；Home Assistant 仍会通过 Supervisor 发现本加载项 |

### 其他

| 选项 | 说明 |
|------|------|
| `preferences_file` | 运行时偏好（如音量）持久化使用的 JSON 文件路径 |

## 自定义唤醒词

唤醒词模型根目录位于 `/share/voice-assistant/wakewords`，分为三类，每类下有 `microwakeword` 和 `openwakeword` 两个子目录：

| 目录 | 说明 |
|------|------|
| `internal/` | 加载项内置模型，每次启动时刷新 |
| `downloaded/` | 从 Home Assistant 下载的模型 |
| `custom/` | 你自己的模型，可在加载项更新后保留，也可用 Samba / SSH 加载项直接编辑 |

把模型文件放入 `custom/` 对应子目录后，在 `wake_word` 选项中填写模型文件名即可。
