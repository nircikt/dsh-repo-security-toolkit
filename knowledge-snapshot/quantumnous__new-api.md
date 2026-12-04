# 知识卡片：QuantumNous/new-api

- 来源：https://raw.githubusercontent.com/QuantumNous/new-api/main/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:40:00+08:00

## 能力
自托管 AI 网关，面向应用、智能体与团队。统一接入 OpenAI/Anthropic/Gemini/Azure OpenAI/AWS Bedrock/Vertex AI/DeepSeek/Qwen 等上游，提供路由、访问控制、用量与成本管理。支持 OpenAI Chat/Responses、Anthropic Messages、Gemini、Realtime WebSocket、Images/Audio/Embeddings/Rerank、任务插件。

## 用法要点
- Docker 本地启动：`docker run --name new-api -d --restart unless-stopped -p 127.0.0.1:3000:3000 -e TZ=Asia/Shanghai -v "$(pwd)/data:/data" calciumion/new-api:latest`，完成 setup wizard 创建管理员。
- Docker Compose：默认启动 New API + PostgreSQL + Redis，需改密码、设 SESSION_SECRET、HTTPS 时设 SESSION_COOKIE_SECURE=true 与 SESSION_COOKIE_TRUSTED_URL。
- 开发：后端 Go+Gin，前端 React 19+TypeScript+Rsbuild+Bun；先 `cd web && bun install --frozen-lockfile && bun run build`，再 `go run .`。
- 环境变量：SQL_DSN、LOG_SQL_DSN、REDIS_CONN_STRING、SESSION_SECRET、CRYPTO_SECRET、SESSION_COOKIE_SECURE、SESSION_COOKIE_TRUSTED_URL、TRUSTED_PROXIES。

## 限制
- 许可证 AGPL-3.0，附加 Section 7 条款：修改版必须保留作者署名与指向原项目的可见链接。
- 仅限合法授权的 AI API 网关、组织级认证、多模型管理、用量分析与私有部署；须合规取得上游 key/账号/权限并遵守上游 ToS 与法规。
- 公开提供生成式 AI 服务须完成备案、许可、内容安全、实名、日志留存、税务、支付与上游授权等义务。

## 验证
- README 原文已落盘（本文件）。
- 未在本机部署（shell 不可用）。