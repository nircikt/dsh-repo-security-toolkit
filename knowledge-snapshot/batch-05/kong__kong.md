# kong/kong

- 来源: https://github.com/kong/kong
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kong/kong/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Kong Gateway：云原生、平台无关、可扩展的 **API · LLM · MCP** 网关，高性能、插件可扩展。
- 提供 AI 流量能力：多 LLM 支持、语义安全、MCP 流量安全与可观测、LLM/MCP 治理。
- 核心功能：路由、负载均衡、健康检查、认证授权（JWT、basic auth、OAuth、ACL 等）、代理、SSL/TLS 终止、L4/L7 连接。
- 通用 LLM API：跨 OpenAI、Anthropic、Gemini、AWS Bedrock、Azure AI、Databricks、Mistral、Huggingface 等路由。
- 60+ AI 功能（AI 可观测、语义安全与缓存、语义路由等）、MCP 自动生成。
- 插件生态（Plugin Hub），Lua/Go/JavaScript 插件开发。
- 部署：声明式无数据库、混合部署（控制面/数据面分离），原生 Kubernetes Ingress Controller。

## 用法
- 快速开始：`git clone https://github.com/Kong/docker-kong` → `cd compose/` → `KONG_DATABASE=postgres docker-compose --profile database up`。
- 端口：8000（流量）、8001（Admin API/decK）、8002（Kong Manager Web UI）。
- AI Gateway：参考官方 AI 文档。
- 安装：见 https://konghq.com/install/#kong-community。

## 限制
- 许可证：Apache 2.0（社区版）；Konnect Cloud 为商业订阅。
- 面向 API/AI/MCP 网关场景，部署与运维成本较高。
- 高级功能（Konnect、企业支持）需商业订阅。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
