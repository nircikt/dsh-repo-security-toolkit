# elixir-vibe/llm_proxy

## 元数据
- **仓库**: elixir-vibe/llm_proxy
- **区间**: batch-03 第 110 个（84–125）
- **来源**: https://raw.githubusercontent.com/elixir-vibe/llm_proxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT（© 2026 Danila Poyarkov）

## 能力
- LLMProxy：自托管、Elixir 原生的 LiteLLM 替代；一个 API 前置 OpenAI、Anthropic、OpenRouter、Kimi Code、OpenAI Codex 与自定义 OpenAI 兼容提供商，统一切换模型、加回退、控制花费，应用无需改动。
- 应用用稳定模型名（`fast`/`smart`/`cheap`），由网关决定映射、故障转移、鉴权与配额；上游凭证与用量数据留在自控基础设施。
- 两种用法：
  - 库模式：Elixir 应用内直接调用 `LLMProxy.chat/2`（用宿主 Ecto repo，可关 HTTP 监听，Phoenix 挂载路由）。
  - 独立模式：构建内置 OTP release，本地 DuckDB（经 QuackDB）存储 + 自带 HTTP 监听，监听 127.0.0.1，置于反向代理/服务网格后。
- 接口：OpenAI Chat Completions、OpenAI Responses、Anthropic Messages、`LLMProxy.chat/2`、ReqLLM。
- 路由策略：`:ordered`（稳定顺序回退）、`:shuffle`、`:round_robin`、`:weighted_shuffle`、`:lowest_cost`、`:latency_aware`（探索冷部署后优先低中位延迟，流式用首 token 时间；采样与陈旧路由键 5 分钟过期）。
- 内置提供商：OpenAI、Anthropic、OpenRouter、OpenAI Codex OAuth；自定义 OpenAI 兼容服务用命名提供商（ReqLLM `adapter` + `base_url` + 独立 `token_pool`），无需写提供商模块。
- 治理与观测：每请求经统一控制链——解析 actor/key → 模型访问与配额窗口 → 护栏与确定性缓存 → 选健康部署与凭证 → 带超时/重试/回退/熔断执行 → 记录用量/估算成本/延迟/trace（默认不存 prompt 与输出，显式开启才捕获内容）→ 发 OpenTelemetry span 并回传 trace ID。
- 可选 Incant 集成：`LLMProxy.Admin` 提供 API key、提供商 token、trace、消息的资源描述与操作及实时用量看板；公开网关不暴露 admin UI。
- 流式响应在上游静默期发心跳，保留 OpenAI/Anthropic 事件载荷。
- 文档：hexdocs.pm/llm_proxy（Getting Started、库/独立模式、提供商与路由、治理、缓存护栏、admin、部署、配置速查、HTTP API、架构、API 参考）。
- 开发：`mix deps.get`、`mix test`（确定性单测/组件测试）、`mix integration`（真实提供商，可能计费）、`mix e2e`（真实 HTTP 边界）、`mix ci`。

## 用法
```elixir
# mix.exs
{:llm_proxy, "~> 0.1"}
```
```elixir
# 库模式（config/runtime.exs）
config :llm_proxy,
  repo: MyApp.Repo,
  http_enabled: false,
  master_key: System.fetch_env!("LLM_PROXY_MASTER_KEY"),
  providers: %{"openai" => %{api_keys: System.fetch_env!("OPENAI_API_KEYS")}},
  models: [fast: [route: [to: :openai, model: "gpt-4.1-mini"]]]
```
```bash
mix igniter.install llm_proxy
mix llm_proxy.migrate
```
```elixir
{:ok, response} = LLMProxy.chat("Summarize this incident", model: "fast", api_key: llm_proxy_key)
```
独立模式：
```bash
export MASTER_KEY="replace-with-a-long-random-key"
export LLM_PROXY_PROVIDER_KEYS='{"openai":["sk-..."]}'
export LLM_PROXY_CONFIG_TOML="/etc/llm-proxy/config.toml"
```
```curl
curl http://127.0.0.1:4000/v1/chat/completions \
  -H "authorization: Bearer $LLM_PROXY_KEY" -H "content-type: application/json" \
  -d '{"model":"fast","messages":[{"role":"user","content":"Hello"}]}'
```

## 限制
- 要求 Elixir 1.17+；Phoenix、SQLite、Igniter、Incant 为可选依赖，按部署选装。
- 独立模式存储为 DuckDB（经 QuackDB），配置仅经环境变量传密钥与 TOML 路径。
- 需要 Elixir/OTP 生态经验，非开箱即用；提供商适配与回退语义需按文档配置。
- 集成/端到端测试调用真实提供商可能产生计费。
- 面向自托管 LLM 网关，无官方云托管。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
