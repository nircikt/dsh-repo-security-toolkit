# 知识卡片：wei-shaw/sub2api

- 来源：https://raw.githubusercontent.com/wei-shaw/sub2api/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
Sub2API：AI API 网关平台，用于分发/管理 AI 产品订阅的 API 配额。用户用平台签发的 API Key 访问上游 AI 服务，平台负责鉴权、计费、负载均衡、请求转发。技术栈 Go 1.27 + Vue 3 + PostgreSQL 15+ + Redis 7+。特性：多账号管理（OAuth/API Key）、API Key 分发、Token 级精确计费、智能调度（粘性会话）、并发控制、速率限制、内置支付（EasyPay/支付宝/微信/Stripe）、管理面板、复合分组（多供应商路由）、外部系统集成；支持 Grok/xAI、TypeSafe/Jev、Antigravity、OpenAI 图像异步任务等。

## 用法要点
- 部署：Docker Compose（推荐生产）、Apple container（macOS 26）、源码构建。
- 源码构建：前端 `pnpm install && pnpm run build`；后端 `go build -tags embed -ldflags="-X main.Version=${VERSION}" -o sub2api ./cmd/server`；`cp deploy/config.example.yaml ./config.yaml` 后 `./sub2api`。
- 初始管理员仅由首次运行 `http://<host>:8080` 的 setup 向导创建（config.yaml 里的 admin 字段不生效）。
- Simple Mode：`RUN_MODE=simple` 给个人/内部团队快速使用，隐藏 SaaS 计费。

## 限制
- 许可证 LGPL-3.0（或更高）。
- README 明确风险提示：使用可能违反 Anthropic 等上游 ToS，风险自负；仅用于技术学习研究；无商业授权。
- 生产需收紧 `security.url_allowlist`（HTTPS-only）、配置 `server.trusted_proxies` 等。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200（正文超长，含部署/配置细节）。
- 未在本机部署（shell 不可用）。