# quantumnous/new-api

- 来源: https://github.com/QuantumNous/new-api
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:18+08:00
- 能力: 自托管 AI 网关（模型/应用/代理）。统一 OpenAI Chat/Responses、Anthropic Messages、Gemini、Realtime WS、Images/Audio/Embeddings/rerank 等接口；模型映射、渠道优先级/权重、重试、亲和、多上游 key；配额/订阅/用量日志/缓存计费/表达式定价；用户/分组/细粒度权限/API key 限制、OAuth/OIDC/passkey/2FA；JS 任务插件；Web 控制台多语言。Go+Gin 后端，React19 前端。
- 用法: Docker `docker run -p 127.0.0.1:3000:3000 -v $(pwd)/data:/data calciumion/new-api:latest`；Compose 起 New API+PostgreSQL+Redis；客户端 base URL 设 `http://localhost:3000/v1`。
- 限制: AGPLv3 + Section 7 附加条款（须保留署名与原始链接）；公开运营须完成备案/许可/内容安全等合规义务；多节点须共享主库与认证密钥。
- 验证: HTTP 200，README 含能力表、协议端点表与 Compose 部署说明。