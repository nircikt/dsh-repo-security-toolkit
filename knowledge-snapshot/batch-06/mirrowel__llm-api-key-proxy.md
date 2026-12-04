# mirrowel/llm-api-key-proxy

- 来源: https://github.com/Mirrowel/LLM-API-Key-Proxy
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
自托管通用 LLM API 代理 + 弹性（resilience）Python 库：「One proxy. Any LLM provider. Zero code changes.」两组件：1) FastAPI 代理，提供通用 `/v1/chat/completions`（OpenAI 格式）与 `/v1/messages`（Anthropic 格式）端点，兼容 Claude Code、Opencode、Continue、Roo/Kilo Code、Cursor、JanitorAI、SillyTavern 等任何支持自定义 base URL 的应用；2) rotator_library 弹性库：async 原生（asyncio+httpx）、key 轮换、错误 failover、限流处理、智能冷却（10s→30s→60s→120s 递增）、key 级锁定。模型格式 `provider/model_name`（gemini/openai/anthropic/openrouter/gemini_cli/…LiteLLM 全部 provider）。独家 provider 支持：Gemini CLI（OAuth 登录内部端点、更高限额、免费/付费层检测、配额分组与基线追踪）。TUI 管理（配置/凭据/配额统计/热重载）、模型黑白名单（通配符）、并发控制、温度覆写、加权随机轮换、请求级日志/原始 I/O 日志。部署：Windows exe、macOS/Linux 二进制、Docker（ghcr.io，多架构）、Render/Railway/Vercel、VPS systemd。

## 用法
- Windows: 下载 release 解压运行 `proxy_app.exe`（TUI）
- Docker: `docker compose up -d`（先 `cp .env.example .env`、`mkdir usage`）
- 源码: `pip install -r requirements.txt && python src/proxy_app/main.py [--host --port --enable-request-logging --enable-raw-logging --add-credential]`
- 应用接入: base URL `http://127.0.0.1:8000/v1`，API Key 为 `PROXY_API_KEY`；Claude Code 走 settings.json 的 `ANTHROPIC_BASE_URL`
- 端点: /、/v1/chat/completions、/v1/messages、/v1/messages/count_tokens、/v1/embeddings、/v1/models、/v1/providers、/v1/token-count、/v1/cost-estimate
- 凭据: TUI「Manage Credentials」或 `python -m rotator_library.credential_tool`

## 限制
- 属 LLM API 中转工具，凭据/配额由所配置 provider 决定。
- 双许可：proxy 应用 MIT，rotator_library LGPL-3.0。
- OAuth（Gemini CLI）需本地完成浏览器认证再挂载 oauth_creds/ 或导出环境变量。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未部署/运行。