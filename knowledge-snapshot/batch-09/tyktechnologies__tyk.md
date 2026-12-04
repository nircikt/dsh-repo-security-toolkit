# tyktechnologies/tyk

- 来源: https://github.com/tyktechnologies/tyk
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 云原生开源企业级 API/AI 网关（Go）。支持 REST/GraphQL/TCP/gRPC/MCP；认证（JWT/Bearer/Basic/证书）、限流配额、OpenAPI(OAS 2/3) 导入、内容转换、插件（Python/JS/Go/gRPC）、版本管理、细粒度访问控制、Block/Allow/Ignore、分析日志、CORS、Webhook、IP 白名单、无损热重载、K8s 声明式（Tyk Operator）；MCP Gateway 对 JSON-RPC 按 tool/resource/prompt 策略管控；AI Studio 管 LLM。
- 用法: Docker Compose 跑 tyk-gateway + Redis，`curl localhost:8080/hello` 验证；或 Helm/Ansible/包管理器/源码 `go build`；企业版用 tyk-install（需 licence）。
- 限制: MPLv2（ee 目录商业许可）；测试需 Redis；官方支持 Linux amd64/i386/arm64。
- 验证: raw HEAD 200，含 features/getting started/install/licensing/compile。