# berriai/litellm

- 来源 URL: https://github.com/berriai/litellm
- 采集方式: web_fetch https://raw.githubusercontent.com/berriai/litellm/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 开源 AI 网关，用 OpenAI 格式统一调用 100+ LLM 提供商（OpenAI/Anthropic/Gemini/Bedrock/Azure 等）；Python SDK 与 Proxy Server 两种形态；虚拟密钥、花费追踪、护栏、负载均衡、管理面板、自动路由（Auto Router）、A2A 代理、MCP 网关、Agent Harness（Claude Code/Codex/OpenCode/pi/Deep Agents）、8ms P95@1k RPS。
- 用法要点: SDK `uv add litellm` → `from litellm import completion`；网关 `uv tool install 'litellm[proxy]'` + `litellm --model <model>`，OpenAI 客户端指向 `http://0.0.0.0:4000`；Docker/Terraform(AWS/GCP)/Helm 部署；`-stable` 镜像经 12h 压测。
- 限制: 企业功能（SSO/高级安全/专业支持）需商业许可；部分 provider 仅部分端点；litellm 与 litellm-core 不可同环境混装；文档在独立仓库。
- 验证状态: ok（README 抓取成功，HTTP 200）