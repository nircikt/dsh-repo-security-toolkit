# 知识卡片：fatedier/frp

- 来源：https://raw.githubusercontent.com/fatedier/frp/dev/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:40:00+08:00

## 能力
快速反向代理，把 NAT/防火墙后的本地服务暴露到公网。支持 TCP/UDP/HTTP/HTTPS，P2P 连接模式。功能：配置文件（TOML/YAML/JSON）、环境变量、Dashboard、Client Admin UI、Prometheus 监控、Token/OIDC 认证、TLS、热重载、端口限制、端口复用、带宽限制、TCP 多路复用、KCP/QUIC、连接池、负载均衡、健康检查、HTTP Host 改写、真实 IP、Basic Auth、子域名、URL 路由、TCP 端口复用、PROXY 连接、端口范围映射、客户端/服务端插件、SSH 隧道网关、VirtualNet（Alpha）。

## 用法要点
- 服务端 frps.toml：`bindPort = 7000`，启动 `./frps -c ./frps.toml`。
- 客户端 frpc.toml：`serverAddr`、`serverPort`、`[[proxies]]` 配置 localIP/localPort/remotePort，启动 `./frpc -c ./frpc.toml`。
- SSH 示例：`ssh -oPort=6000 test@server`。
- 配置支持 `includes` 拆分、环境变量 `{{ .Envs.* }}`。
- Dashboard：`webServer.addr/port`，默认 127.0.0.1:7500。
- 认证：token（默认）或 OIDC Client Credentials。
- 热重载：`frpc reload -c ./frpc.toml`；校验：`frpc verify -c ./frpc.toml`；状态：`frpc status -c ./frpc.toml`。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE）。
- v2 开发中，与 v1 不兼容；当前以 v1 优化为主。
- 部分杀软会误报 frpc 为恶意软件（因反向代理能力），需加白。
- VirtualNet 为 Alpha 特性，默认关闭。

## 验证
- README 原文已落盘（本文件）。
- 未在本机部署（shell 不可用）。