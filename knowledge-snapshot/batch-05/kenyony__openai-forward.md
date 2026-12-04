# kenyony/openai-forward

- 来源: https://github.com/kenyony/openai-forward
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kenyony/openai-forward/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 面向大语言模型的高效转发服务：用户请求速率控制、Token 速率限制、智能预测缓存、日志管理、API 密钥管理。
- 可代理本地模型（LocalAI 等）或云端模型（OpenAI、Gemini 等）。
- 基于 uvicorn/aiohttp/asyncio 实现异步高性能。
- 全能转发、多目标路由、黑白名单、自动重试、自定义秘钥、实时响应日志、对话日志。
- v0.7.0 起支持 WebUI 配置，缓存后端切换为 FlaxKV。

## 用法
- 安装：`pip install openai-forward`（或 `openai-forward[webui]`）。
- 启动：`aifd run`，带 WebUI：`aifd run --webui`（WebUI 默认 http://localhost:8001）。
- 代理 OpenAI：设置 `base_url="https://api.openai-forward.com/v1"`。
- 代理本地/任意云模型：通过 `.env` 的 `FORWARD_CONFIG` 配置多目标路由（如 LocalAI、Gemini、LiteLLM）。
- 智能缓存：`extra_body={"caching": True}` 控制缓存行为。
- 日志转换：`aifd convert` 将对话日志转 JSON。

## 限制
- 许可证：MIT。
- README 声明自建代理服务仅供个人学习研究，勿商用。
- v0.7.0 后配置与之前版本不兼容。
- 依赖上游模型 API 可用性。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
