# rabneer/agentbox

- 来源: https://github.com/RABNEER/AgentBox
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:18+08:00
- 能力: 面向 AI Agent 的邮件与身份层（Rust 核心 + MCP 协议）。给自主 agent 机器原生邮箱身份、收件箱（SMTP/IMAP/HTTP）、出站 SMTP 中继、实时事件总线(<0.001ms)、OTP 隔离器(<0.14ms)、SafeLink 反钓鱼、TaskDetector 自动解析 [TASK:BUG] 工单、Agent 任务协议（dispatch/claim/update/complete/audit）、能力域与对象级邮箱归属鉴权、Model Armor 提示注入/PII 脱敏、OpenTelemetry 风格可观测性、内嵌 SQLite。
- 用法: `npx agentbox-mail init` 自动配置 MCP；`npx agentbox-mail mcp` 起 stdio 服务；`npx agentbox-mail agent create support --email support@mycompany.com --capabilities "inbox.read,email.send"`；Rust 守护 `cargo build --release && ./target/release/agentbox-mail server --port 3000`；可部署 Google Cloud Run。
- 限制: MIT；auth_token 仅创建时显示一次须安全保存；默认 HTTP 明文（生产需 TLS/反代）。
- 验证: HTTP 200，README 含基准测试（p50 431.5µs、2213 cycles/s）与架构图。