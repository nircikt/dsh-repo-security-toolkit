# portkey-ai/gateway

- 来源: https://github.com/Portkey-AI/gateway
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/portkey-ai/gateway/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: Portkey AI Gateway——轻量开源 AI 网关，用一套 OpenAI 兼容 API 路由到 250+/1600+ 个 LLM（OpenAI/Azure/Anthropic/Gemini/Bedrock/Groq/Mistral/Ollama 等 45+ provider）。支持自动重试/回退、负载均衡、条件路由、guardrails、多模态、缓存、用量分析、虚拟 Key/RBAC、MCP Gateway；<1ms 延迟、122kb 体积；可本地/Node/Docker/Cloudflare/EC2/K8s 部署。
- 用法: `npx @portkey-ai/gateway`（本地 http://localhost:8787/v1，控制台 /public/）；`pip install portkey-ai` 用 Portkey client（provider=..., Authorization=key）调用；configs 定义 retry/guardrails 等。
- 限制: 企业特性（SSO/缓存/可观测/prompt 管理）在 hosted/enterprise；需各 provider API Key；MIT。
- 验证: 文档/源码分析（仅采集 README，未部署）。