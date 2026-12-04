# 知识卡片：wei-Shaw/sub2api

- 来源：https://raw.githubusercontent.com/wei-Shaw/sub2api/main/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:30:00+08:00

## 能力
AI API 网关平台，用于分发与管理 AI 产品订阅的 API 配额。支持多账号管理（OAuth/API Key）、API Key 分发、Token 级计费、智能调度（粘性会话）、并发控制、限流、内置支付（EasyPay/Alipay/WeChat Pay/Stripe）、管理面板、复合组路由、外部系统集成。

## 用法要点
- 部署方式：Docker Compose（推荐生产）、Apple container（macOS 26+）、源码构建。
- 源码构建前置：Go 1.21+、Node.js 18+、PostgreSQL 15+、Redis 7+。
- 构建：前端 `pnpm install && pnpm run build`，后端 `go build -tags embed -ldflags="-X main.Version=${VERSION}" -o sub2api ./cmd/server`。
- 初始管理员账号仅通过首次启动的 setup wizard 创建（`http://<host>:8080`），config.yaml 中的 admin 字段不生效。
- Simple Mode：`RUN_MODE=simple` 隐藏 SaaS 功能并跳过计费；生产需 `SIMPLE_MODE_CONFIRM=true`。
- 支持 Grok/xAI OAuth 与 API Key、TypeSafe/Jev、Antigravity 等上游。

## 限制
- 许可证 LGPL-3.0。
- README 明确警告：使用可能违反 Anthropic 等上游 ToS，风险自负；仅限技术学习研究；未授权任何商业运营。
- 安全：生产环境应启用 HTTPS、URL allowlist、CORS allowlist、trusted_proxies、Turnstile 等。

## 验证
- README 原文已落盘（本文件）。
- 未在本机部署运行（shell 不可用）。