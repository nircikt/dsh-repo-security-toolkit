# vincenzo-afk/ghosthub

- 来源: https://github.com/vincenzo-afk/ghosthub
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 跨平台 Flutter 一次性邮箱客户端（mail.tm API）。创建临时邮箱、收信、读完整邮件（HTML+纯文本）；Riverpod 状态管理、flutter_secure_storage 安全存储会话、启动恢复、下拉刷新 + 可配置轮询（5-300s）、指数退避重试、已读/删除/复制/头信息；Android/iOS/Linux/macOS/Web/Windows 平台工程。
- 用法: 装 Flutter，`git clone` + `flutter pub get` + `flutter run`；Generate Email 建号，Mailbox 收信，Settings 配轮询；`flutter analyze`/`flutter test`；构建 apk/appbundle/ios/web。
- 限制: 无 LICENSE 文件（未声明开源许可）；附件仅显示元数据不下载；Android release 仍用 debug 签名；勿用于敏感/金融/找回通信。
- 验证: raw HEAD 200。