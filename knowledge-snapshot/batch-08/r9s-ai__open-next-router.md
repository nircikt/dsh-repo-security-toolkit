# r9s-ai/open-next-router

- 来源: https://github.com/r9s-ai/open-next-router
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:18+08:00
- 能力: 轻量 DSL 驱动 LLM 网关（onr）。nginx 风格原子 DSL（config/onr.conf + config/providers/*.conf）声明路由/鉴权/请求响应转换/SSE 解析/用量提取；热重载(SIGHUP + 文件 watch)；兼容补丁改 .conf 即可；流式归一化；单行请求日志含 usage/cost；支持 Gemini 原生 v1beta、模型 round-robin、上游按 provider HTTP 代理、OAuth token 持久化、keys.yaml 加密(AES-256-GCM)/env 覆盖、onr-admin CLI、onr-core 子模块。Go+Gin。
- 用法: 一键装 `curl ... install_onr_service.sh | sudo bash -s -- --mode service --api-key change-me`；源码 `go run ./cmd/onr --config ./onr.yaml`；调用 `curl http://127.0.0.1:3300/v1/chat/completions -H "Authorization: Bearer change-me"`。
- 限制: MIT；需自备上游 provider key；配置/DSL 学习成本；多模块 go.work 布局。
- 验证: HTTP 200，README 含 DSL 示例、架构图与 quick start。