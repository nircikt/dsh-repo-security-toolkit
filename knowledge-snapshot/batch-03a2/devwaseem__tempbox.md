# devwaseem/tempbox

- 来源: https://github.com/devwaseem/tempbox
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: TempBox —— 基于 Mail.tm 的 macOS 原生即时一次性邮箱客户端；支持创建多账号、下载邮件原文、下载附件、新消息通知、未读消息过滤。MIT 许可。
- 用法: 从 GitHub Releases 下载 macOS 应用安装；核心依赖 devwaseem/MailTMSwift（封装 Mail.tm API）与 hmlongco/Resolver 依赖管理框架。
- 限制: 仅 macOS 平台；强依赖 Mail.tm 在线服务，服务不可用即失效；未提供跨平台、CLI 或直接 API 接口。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “Instant disposable emails for Mac powered by Mail.tm” 与 MIT 许可。
