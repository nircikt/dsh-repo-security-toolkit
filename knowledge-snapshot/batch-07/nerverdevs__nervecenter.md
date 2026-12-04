# nerverdevs/nervecenter

- 来源: https://github.com/nerverdevs/nervecenter
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nerverdevs/nervecenter/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 该仓库 README 实为 CLIProxyAPI（OpenAI/Gemini/Claude/Codex/Grok 兼容的 CLI 代理服务器，多账号轮询负载均衡、OAuth 登录、流式/非流式/WebSocket、函数调用、多模态、可嵌入 Go SDK）的副本/分支说明。为本地 OpenAI/Anthropic/Gemini 兼容端点，供 Claude Code/Codex 等工具无 API Key 使用订阅。
- 用法: 按 CLIProxyAPI 方式运行代理，OAuth 登录各 provider（Gemini/OpenAI/Claude/Grok），配置 config.yaml，客户端指向本地端点；提供 Management API 与多种第三方面板/托盘。
- 限制: 需各 provider 账号；MIT（上游 CLIProxyAPI）；README 与上游一致，注意甄别是否为镜像。
- 验证: 文档/源码分析（仅采集 README，未运行）。