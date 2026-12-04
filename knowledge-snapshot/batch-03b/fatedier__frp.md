# fatedier/frp

## 元数据
- **仓库**: fatedier/frp
- **区间**: batch-03b 第 122 个（105–125）
- **来源**: https://raw.githubusercontent.com/fatedier/frp/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:09+08:00（Asia/Singapore）
- **许可证**: 未在 README 徽章/正文声明（仓库根有 LICENSE，README 未写明）

## 能力
- **frp**：高性能反向代理，把位于 NAT/防火墙后的本地服务器暴露到公网；支持 TCP、UDP、HTTP、HTTPS，可按域名转发请求到内部服务；支持 P2P 连接模式（xtcp）。
- 代理类型：tcp、udp、http、https、tcpmux（HTTP CONNECT 多路复用）、stcp（secret tcp，预共享密钥私密暴露）、xtcp（P2P 直连，需 frps 中转协商）、udp。
- 隧道能力：
  - 多 SSH 服务共享同一端口（tcpmux + httpconnect 多路复用）。
  - 自定义域名访问内网 Web（vhostHTTPPort / vhostHTTPSPort + customDomains）。
  - DNS 查询转发（udp 转发到 8.8.8.8:53 之类）。
  - Unix domain socket 暴露为 TCP（如 Docker daemon socket）。
  - 静态文件服务、http2https / https2http / https2https 协议转换插件。
  - STCP 私密暴露 + 访客模式（secretKey 预共享密钥）。
  - P2P 模式（xtcp，STUN 打洞，可能不适用于所有 NAT 类型，失败回退 stcp）。
- 功能特性：
  - 配置：TOML/YAML/JSON（INI 已废弃），支持环境变量模板、多文件 includes。
  - 服务端 Dashboard（webServer，7500 端口）与客户端 Admin UI（7400），支持 Store 动态代理管理（运行时增删改代理/visitors，持久化 db.json，重启恢复）。
  - 监控：metricsServer（Prometheus 指标、/healthz、可选 pprof），7 天监控数据缓存。
  - 认证：token（支持文件 tokenSource）与 OIDC（Client Credentials）；可选对心跳/新工作连接也做认证。
  - 传输：TLS（默认启用，v0.50.0+）、加密、压缩、KCP、QUIC、TCP 流多路复用、连接池、带宽限制（客户端/服务器端）、负载均衡（group + groupKey）、健康检查（tcp/http）。
  - HTTP 增强：Host 头重写、自定义请求/响应头、X-Forwarded-For / Proxy Protocol 获取真实 IP、HTTP Basic Auth、自定义子域、URL 路由（locations）、TCP 端口复用（tcpmux）。
  - 端口范围映射（Go template parseNumberRangePair）、客户端插件（unix_domain_socket、http_proxy、socks5、static_file 等）、服务端管理插件（gofrp/plugin）、SSH 隧道网关（v0.53.0+，`ssh -R` 直接穿透）、VirtualNet（v0.62.0+ ALPHA，TUN 虚拟网络，IP 级互联）。
  - Feature Gates 机制（ALPHA/BETA/GA 生命周期）。
- 相关项目：gofrp/plugin（服务端插件）、gofrp/tiny-frpc（轻量客户端，最小约 3.5MB，基于 ssh 协议）。

## 用法
- 服务端（有公网 IP 的 A 机）：frps.toml 设 `bindPort = 7000`，`./frps -c ./frps.toml`。
- 客户端（内网 B 机）：frpc.toml 设 `serverAddr = "x.x.x.x"`、`serverPort = 7000`，`[[proxies]]` 配 name/type/localIP/localPort/remotePort，`./frpc -c ./frpc.toml`。
- SSH 访问：`ssh -oPort=6000 test@<server_ip>`；tcpmux 多 SSH：`ssh -o 'proxycommand socat - PROXY:x.x.x.x:%h:%p,proxyport=5002' test@machine-a.example.com`。
- HTTP 域名穿透：frps 设 vhostHTTPPort，frpc 设 type=http + customDomains，域名 A/CNAME 指向 frps。
- STCP/P2P：frpc 配 stcp/xtcp 代理（secretKey），另一 frpc 配 visitors 才能访问。
- 认证：auth.method = token（或 oidc）；TLS：`transport.tls.enable = true`（默认开）；加密/压缩：`transport.useEncryption/useCompression`。
- 热加载：frpc 配 webServer 后 `frpc reload -c ./frpc.toml`；状态查看：`frpc status`；配置校验：`frpc verify`。
- 服务端限制端口：frps.toml `allowPorts`；带宽限制：per-proxy `transport.bandwidthLimit`（MB/KB）。
- SSH 隧道网关：frps.toml `sshTunnelGateway.bindPort = 2200`，直接 `ssh -R :80:127.0.0.1:8080 v0@<frp> -p 2200 tcp --proxy_name "test-tcp" --remote_port 9090`。
- 开发：feature gates `featureGates = { VirtualNet = true }` 开启实验功能；V2 计划中，不兼容 V1；部分杀软会误报 frpc，需加白。

## 限制
- P2P（xtcp）依赖 NAT 类型，部分网络下打洞失败需回退 stcp；frps 仍需要（协商 + 数据可不经 frps）。
- 杀软可能将 frpc 误报为恶意软件并删除（issue 3637），需加白名单。
- INI 配置已废弃，新功能只在 TOML/YAML/JSON；V2 与 V1 不兼容。
- 免费开源依赖赞助维持，迭代速度受限于维护者业余时间。
- HTTP 域名穿透需自备域名与 DNS；subdomainHost 模式下 customDomains 不能是 subdomainHost 的子域。
- 默认 dashboard 口令 admin/admin（webServer.user/password 可选配置），公网暴露需修改并加 TLS。
- `metricsServer` 默认绑定 127.0.0.1，公网监控需自行配置认证与 TLS。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
