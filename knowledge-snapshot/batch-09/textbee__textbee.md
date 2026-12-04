# textbee/textbee

- 来源: https://github.com/textbee/textbee
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 开源 Android SMS 网关。把手机变成 SMS API，通过 REST/webhook/MCP 收发短信（Twilio 替代品）。NestJS API + Next.js 仪表盘 + Kotlin Android App；批量 CSV、定时（72h）、多设备多 SIM、投递状态、账户级历史、HMAC-SHA256 签名 webhook、官方 JS/Python SDK 与 MCP server、API key 可吊销、可自托管（Docker Compose + MongoDB + Redis + Firebase）。
- 用法: 注册账号→装 APK→扫码/密钥连设备→仪表盘 Generate API Key；`curl -X POST https://api.textbee.dev/api/v1/gateway/send-sms -H "x-api-key: ..."`；收信 `GET .../messages?direction=received`；自托管 `docker compose up -d`（3000/3001）。
- 限制: AGPLv3；仅 Android（iOS 不允许）；手机需保持在线；须遵守运营商与短信营销法规；自托管需 Firebase/SMTP/域名 HTTPS。
- 验证: README 快速开始/API/MCP/自托管/架构齐全，raw HEAD 200。