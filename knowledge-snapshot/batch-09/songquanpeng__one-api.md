# songquanpeng/one-api

- 来源: https://github.com/songquanpeng/one-api
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: OpenAI 兼容的多模型 API 网关/中转分发系统（Go + React）。支持 OpenAI/Azure、Claude、Gemini、豆包、文心、通义、星火、ChatGLM、混元、Moonshot、DeepSeek、xAI、Ollama 等数十家；负载均衡、stream、多机部署、令牌/额度/兑换码/渠道/分组管理、模型映射、失败重试、绘图、Turnstile 校验、多种登录方式、主题切换、管理 API。
- 用法: Docker 一键 `docker run ... justsong/one-api`（SQLite 或 MySQL via SQL_DSN）；初始 root/123456；在「渠道」填 API Key，「令牌」生成访问令牌，客户端把 API Base 指向部署地址 `/v1` 即可；支持环境变量 extensive 配置（REDIS/SQL_DSN/NODE_TYPE/SYNC_FREQUENCY 等）。
- 限制: MIT 协议要求保留页脚署名与项目链接；须遵守 OpenAI 条款与法规，禁止未备案对公众提供生成式服务；大并发须配 MySQL+Redis。
- 验证: README 功能/部署/环境变量/FAQ 完整，raw HEAD 200。