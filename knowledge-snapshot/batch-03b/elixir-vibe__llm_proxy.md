# elixir-vibe/llm_proxy

## 元数据
- **仓库**: elixir-vibe/llm_proxy
- **区间**: batch-03b 第 110 个（105–125）
- **来源**: https://raw.githubusercontent.com/elixir-vibe/llm_proxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: MIT © 2026 Danila Poyarkov

## 能力
- 自托管、Elixir 原生的 LiteLLM 替代品：一个 API 前置 OpenAI、Anthropic、OpenRouter、Kimi Code、OpenAI Codex 及自定义 OpenAI 兼容 provider，统一切换模型、添加 fallback、控制花费，而不用改每个调用方。
- 稳定模型名（如 `fast`/`smart`/`cheap`）：路由、failover、访问控制与花费策略集中配置。
- 两种运行模式：
  - **Library mode**：嵌入 Elixir 应用，复用宿主 Ecto repo，进程内调用 `LLMProxy.chat/2`；可挂载 Phoenix 路由（/llm/v1/chat/completions、/messages、/responses、/moderations 等）。
  - **Standalone mode**：OTP release + DuckDB（经 QuackDB）本地存储 + 独立 HTTP 监听器（默认 127.0.0.1，置于反代/服务网格后）。
- 路由策略：ordered、shuffle、round_robin、weighted_shuffle、lowest_cost、latency_aware（冷启动探测 + 中位延迟，流式用 TTFT，5 分钟过期，10% 内继续轮换）。
- 治理与可观测：每次请求执行 7 步管控（解析身份→配额/预算→护栏与缓存→选健康部署与凭证→超时/重试/fallback/熔断→记录用量与成本并生成 trace ID→发 OpenTelemetry span）。
- 限额：按应用/客户/团队发 key，限制可用模型，并发、token、请求、缓存、美元限额；凭据集中托管与轮换。
- 内置 provider：OpenAI、Anthropic、OpenRouter、OpenAI Codex OAuth；自定义 OpenAI 兼容服务只需声明 ReqLLM adapter + base_url + 独立 token_pool。
- 安全：默认不留存 prompt/输出（除非显式开启内容捕获）；流式响应带心跳并保留 OpenAI/Anthropic 事件格式；可选 Incant 管理面（key、token、trace、messages、实时用量仪表盘）。

## 用法
- 库模式：mix.exs 加 `{:llm_proxy, "~> 0.1"}`（需 Elixir 1.17+）；config 设 repo、master_key、providers、models；`mix igniter.install llm_proxy` 后 `mix llm_proxy.migrate`；`LLMProxy.chat("...", model: "fast", api_key: ...)` 直接调用；或用 `use LLMProxy.Router` 挂 Phoenix 路由。
- 独立模式：`export MASTER_KEY=...`、`LLM_PROXY_PROVIDER_KEYS='{"openai":["sk-..."]}'`、`LLM_PROXY_CONFIG_TOML=/etc/llm-proxy/config.toml`；TOML 配置 server 端口/public_url、DuckDB/QuackDB 存储、路由重试与 replay 策略、providers 与 models 路由。
- 模型路由：config 中 `routing: :lowest_cost` + 多条 route（to/model/timeout/failure_threshold/cooldown_ms）；公开模型名经 OpenAI Chat、Responses、Anthropic Messages、`LLMProxy.chat/2`、ReqLLM 多路可用。
- 开发：`mix deps.get`、`mix test`（默认确定性）、`mix integration`（真实 provider，可选计费）、`mix e2e`（真实 HTTP 边界）、`mix ci`。

## 限制
- 需要 Elixir/OTP 技术栈，非 Python/Go 生态；集成与运维门槛高于通用网关。
- 库模式依赖宿主 Ecto repo 与迁移；standalone 存储绑定 DuckDB/QuackDB，其他数据库需自行适配。
- 路由状态是节点内短暂的（latency 采样 5 分钟过期），多节点一致性需自行处理；用量记账与路由状态分离。
- 付费集成测试会产生真实账单；公开网关不暴露 admin UI，管理面需另起 Incant 主机经 SafeRPC 消费。
- 自定义 OpenAI 兼容 provider 需按 ReqLLM adapter 约定声明，协议扩展需实现原生模块。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
