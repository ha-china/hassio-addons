# Music Assistant App

Home Assistant 的官方 Music Assistant 应用。

## 关于 Music Assistant

Music Assistant 是一个免费、开源的音乐库管理器，可连接您的流媒体服务和广泛的联网扬声器。将您的 Home Assistant 实例转变为您个人的音乐流媒体中心！

## 功能特性

- 🎵 **多源音乐库**：连接 Spotify、YouTube Music、Qobuz、Tidal 以及更多服务
- 🔊 **通用播放器支持**：兼容 Sonos、Chromecast、AirPlay、DLNA、Squeezebox 以及更多设备
- 🎶 **统一音乐库**：将所有来源的音乐整合在一处
- 🎯 **智能播放**：无缝播放、交叉fade（渐隐）和音频归一化
- 📱 **精美界面**：通过 Home Assistant 实现的现代化 Web 界面
- 🏠 **Home Assistant 集成**：完整集成至 Home Assistant 媒体播放器平台

## 安装

1. 在 Home Assistant 中导航至 **设置** → **应用** → **应用商店**
2. 搜索"Music Assistant"
3. 点击 **安装**
4. 等待安装完成
5. 点击 **启动**
6. 打开 **Web 界面** 以配置 Music Assistant

## 配置

### 可用选项

```yaml
log_level: info
safe_mode: false
```

#### log_level

设置（全局）日志级别：

- `error`：仅显示错误
- `warning`：显示警告和错误
- `info`：正常日志（推荐）
- `debug`：详细的调试日志，便于排查问题

**默认值**：`info`

**建议**：仅在排查问题时考虑使用 `debug` 级别。最好将全局设置保持为仅 `info`。

提示：在 Music Assistant 内部，每个提供者允许您覆盖日志级别。

#### safe_mode

当启用时，Music Assistant 启动时不会加载任何提供者。这对于排查启动问题或与提供者相关的问题非常有用。

**默认值**：`false`

## 开始使用

1. 启动应用后，点击 **打开 Web UI**
2. 跟随上电向导设置您的第一个音乐提供者
3. 连接您的扬声器/播放器
4. 开始欣赏音乐！

### 可选：Home Assistant 集成

为了实现高级自动化和控制，您可以选择在 Home Assistant 中安装 **Music Assistant 集成**。此集成允许您：

- 🤖 从 Home Assistant 自动化和脚本中 **自动播放音乐**
- 🎛️ 使用 Home Assistant 服务 **控制播放**
- 📊 在仪表盘中 **访问播放器状态** 和属性
- 🎵 将 Music Assistant 用于您的 Home Assistant 场景和例行任务

**安装集成的方法如下**：

一旦您安装应用（或网络中的任何 Music Assistant 服务器），Home Assistant 会自动检测到 Music Assistant 服务器。在“设备与服务”页面，您会看到一个欢迎卡片用于发现到的服务器，只需设置简单的集成即可。

**注意**：该应用提供 Music Assistant 服务器，而集成提供 Home Assistant 实体和自动化功能。如果您只想使用 Web 界面，该应用在没有集成的情况下也能完美运行。

## 文档

详细文档请访问：

- 📖 [官方文档](https://music-assistant.io)
- 💬 [社区讨论](https://github.com/orgs/music-assistant/discussions)
- 🐛 [支持和问题追踪](https://github.com/music-assistant/support)
- 💭 [Discord 服务器](https://discord.gg/PZQ6RWbfeS)

## 支持

如果您遇到任何问题：

1. 检查应用日志（可在 Home Assistant 应用页面中找到）
2. 访问 [文档](https://music-assistant.io)
3. 在 [music-assistant/support](https://github.com/music-assistant/support) 搜索现有问题
4. 在 [Discord](https://discord.gg/PZQ6RWbfeS) 或 [GitHub 讨论](https://github.com/orgs/music-assistant/discussions) 寻求帮助

## 更新

这是 **稳定频道**。更新经过彻底测试，适用于日常使用。

### 更新频率

- 主要版本：每几个月发布一次（大约每季度一次）
- 错误修复：根据需要
- 安全更新：立即发布

## 版本信息

该应用使用 Music Assistant 的稳定版。如需获取最新功能，请考虑使用 BETA 或 NIGHTLY 版本（风险自负）。

## 数据存储

所有 Music Assistant 数据均存储于此应用的 data 目录中：

- 音乐库数据库
- 配置设置

因此，对 Home Assistant 内的 Music Assistant 应用程序进行备份将包含您的 Music Assistant 数据。请在更新到新版本之前始终确保进行备份，以便您可以轻松回滚到上一个版本！

## 性能建议

- 使用高速存储介质（推荐使用 SSD）
- 确保足够的内存量（Home Assistant + 本应用最少需要 4GB）
- 保持您的 Music Assistant 实例更新

## 贡献

Music Assistant 是开源项目！欢迎贡献：

- 🐛 [报告错误](https://github.com/music-assistant/support)
- 💡 [建议功能](https://github.com/orgs/music-assistant/discussions)
- 🔧 提交代码合并请求
- 📝 改进文档

请访问 GitHub 上的 [Music Assistant 组织](https://github.com/music-assistant) 做出贡献。

## 许可证

Music Assistant 采用 Apache License 2.0 许可。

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
