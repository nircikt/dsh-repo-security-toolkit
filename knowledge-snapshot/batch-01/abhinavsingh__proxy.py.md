# abhinavsingh/proxy.py

- 来源 URL: https://github.com/abhinavsingh/proxy.py
- 采集方式: web_fetch https://raw.githubusercontent.com/abhinavsingh/proxy.py/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 轻量、可编程、零外部依赖的 HTTP(S)/HTTP2/WebSocket 代理服务器（Python 标准库，~5-20MB 内存，数万连接/秒，threadless asyncio）。功能：TLS 拦截（MITM）、端到端加密、实时 Dashboard（Chrome DevTools Protocol）、Prometheus 指标、PAC、基本认证、IPv4/IPv6、Unix socket、静态文件服务、反向代理、SSH 隧道、GROUT（ngrok 替代）、插件系统（ShortLink/ModifyPostData/MockRestApi/Redirect/FilterByUpstreamHost/Cache/MITM/ProxyPool/FilterByClientIP 等）。
- 用法要点: `pip install proxy.py` → `proxy` 启动（默认 127.0.0.1:8899）；Docker `docker run -it -p 8899:8899 --rm abhinavsingh/proxy.py:latest`；插件 `--plugins proxy.plugin.ProxyPoolPlugin`；`--enable-web-server`、`--enable-reverse-proxy`、`--enable-dashboard`（/dashboard）；TLS 拦截需 --ca-key-file/--ca-cert-file/--ca-signing-key-file；可嵌入（Blocking/Non-blocking/Ephemeral Port）。
- 限制: 插件 API 开发期可能 breaking change；Docker 镜像在 macOS 因 vpnkit 不兼容损坏；TLS 拦截对证书固定客户端会失败。
- 验证状态: ok（README 完整抓取，内容较长被截断但主体完整）