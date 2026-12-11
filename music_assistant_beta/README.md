# 音乐助手 (BETA) 应用

音乐助手的官方 BETA 发布渠道。

## ⚠️ 重要通知

这是音乐助手的 **BETA 版本**。它包含在稳定版发布前进行测试的新功能和改进。

**如果您想使用此应用：**

- 希望提前获取新功能
- 愿意帮助测试并报告问题
- 能容忍偶发的错误或不稳定
- 希望为提升音乐助手贡献力量

**如果您不想使用此应用：**

- 始终需要一个稳定、可投入生产使用的系统
- 不适用于自行排查问题
- 无法承担音乐系统中出现的任何停机时间

## 什么是 BETA？

BETA 版本是功能完整的发行版，在成为稳定版前进行测试。通常包含：

- ✨ 尚未加入稳定版的新功能
- 🔧 性能改进
- 🐛 来自之前版本的错误修复
- 🧪 需要真实世界测试的变更

## 与稳定版的差异

| 方面    | 稳定版               | BETA 版本                                      |
| ------- | -------------------- | ---------------------------------------------- |
| 稳定性  | 高度稳定             | 通常稳定，但可能出现一些问题                  |
| 功能    | 经过良好测试的功能   | 正在测试的新功能                             |
| 更新    | 更新频率较低         | 更新频率较高                                 |
| 使用场景  | 生产环境             | 测试与早期采用                             |

## 报告问题

作为 BETA 测试人员，您的反馈极具价值！请报告您遇到的所有问题：

### 报告前

1. 检查应用程序的日志（如果需要在全局或按提供商级别启用 `调试` 日志）
2. 搜索 [现有问题](https://github.com/music-assistant/support)
3. 如果可能，验证问题是否在稳定版中不存在

### 报告时

包含以下内容：

- 📋 重现问题的步骤
- 📝 应用程序的完整日志（或从音乐助手的网页界面下载完整的日志文件）
- 🔢 音乐助手版本（在 Web UI 中可见）
- 🎵 您正在使用的音乐提供商
- 🔊 受影响的播放器

**报告地点**：[GitHub 支持存储库](https://github.com/music-assistant/support)

## 更新

BETA 版本的更新频率高于稳定版。通常每周一次或略多略少。

## 已知限制和说明

- BETA 版本可能包含破坏性变更
- 某些功能可能尚未完全实现
- 版本之间可能进行数据库迁移
- 性能优化可能仍在进行中
- 无法从稳定版迁移（反之亦然）

提示：如果您想在使用稳定版的同时测试 BETA 版本，只需停止稳定版应用并启动 BETA 应用即可。随后只需停止 BETA 应用并启动稳定版即可恢复到稳定版。两个应用不能同时运行。

## 获取帮助

- 📖 [BETA 文档](https://beta.music-assistant.io)
- 💬 [社区讨论](https://github.com/orgs/music-assistant/discussions)
- 🐛 [报告 BETA 问题](https://github.com/music-assistant/support)
- 💬 [Discord 服务器](https://discord.gg/PZQ6RWbfeS)

## BETA 最新更新

有关此 BETA 版本新增内容的详细信息，请查看 [变更日志](CHANGELOG.md)。

## BETA 测试最佳实践

1. **定期备份**：始终维持最新的备份
2. **监控日志**：留意日志中的问题
3. **报告问题**：通过报告错误帮助我们改进
4. **保持耐心**：某些功能可能无法完美工作
5. **保持更新**：安装更新以获取最新的修复

在 Home Assistant 内备份音乐助手应用也会包括您的音乐助手数据。请务必在更新到新版本之前始终进行备份，以便您随时可以轻松恢复到之前的版本！

## 回滚策略

### 如果出现问题

1. **暂停应用**
2. **从备份中恢复**（您已经做备份了吧？）
3. **报告问题**

## 贡献

作为 BETA 测试人员，您已经在贡献了！您也可以：

- 🐛 [报告详细错误](https://github.com/music-assistant/support)
- 💡 [提出改进建议](https://github.com/orgs/music-assistant/discussions)
- 🔧 提交拉取请求
- 📝 协助编写文档
- 💬 在 [Discord](https://discord.gg/PZQ6RWbfeS) 上帮助他人

请访问 GitHub 上的 [音乐助手组织](https://github.com/music-assistant) 进行贡献。

## 发布周期

```
Development → BETA → Stable
     ↓          ↓        ↓
   Nightly   (您!)   Users
```

BETA 版本是稳定版发布前的最终测试阶段。您的测试有助于确保所有用户的质量！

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
