# resinat/resin

- 来源: https://github.com/Resinat/Resin
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:19+08:00
- 能力: 高性能智能代理池网关。把海量代理订阅聚合成统一入口，支持会话粘性（sticky 路由，同业务账号绑定稳定出口 IP，节点故障无缝切换同 IP）；10 万+节点、被动+主动健康检查/出口 IP 探测/延迟分析、P2C+域名感知加权选路、智能代理链；HTTP 正向/SOCKS5 正向/URL 反向代理；多入站端口热重载；WebUI 可观测、结构化请求日志；跨订阅去重、热重载、持久化、零侵入账号提取（X-Resin-Account 或头部规则）。订阅格式：sing-box JSON、Clash JSON/YAML、URI 行、纯 HTTP 行、Base64。
- 用法: Docker Compose `image: ghcr.io/resinat/resin:latest` + RESIN_ADMIN_TOKEN/RESIN_PROXY_TOKEN；`docker compose up -d` → 浏览器 `http://127.0.0.1:2260` 导入订阅；正向 `curl -x http://127.0.0.1:2260 -U "Default.user_tom:my-token" https://api.ipify.org`；反向 `http://host:2260/token/platform.account/https/target`；源码需 Go 1.26.10 + Node。
- 限制: MIT；须确保对代理节点/目标资源有合法授权并遵守 ToS；禁止未授权访问/控制规避/欺诈；按 AS IS 无担保。
- 验证: HTTP 200，README 含架构卖点、订阅格式、四种 sticky 接入与 FAQ。