# caddyserver/caddy

- 来源 URL: https://github.com/caddyserver/caddy
- 采集方式: web_fetch https://raw.githubusercontent.com/caddyserver/caddy/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 可扩展服务器平台，默认 TLS/HTTPS；Caddyfile 与原生 JSON 配置、JSON API 动态配置、config adapters（Caddyfile/JSON5/YAML/TOML/NGINX 等）、自动 HTTPS（ZeroSSL/Let's Encrypt/本地 CA/ECH）、HTTP/1.1+2+3、模块化架构、无外部依赖（不需 libc）、Go 编写；可作长期运行 Go 程序平台（tls/http 两大内置 app）。
- 用法要点: 从 GitHub Releases 下载放入 PATH；源码 `go build`（Go1.26+）；带版本/插件用 `xcaddy build`；Linux 低端口 `sudo setcap cap_net_bind_service=+ep ./caddy`；主要经 API/CLI 配置；文档 caddyserver.com/docs。
- 限制: 低端口需权限；名称 "Caddy" 为注册商标；商业支持需 Ardan Labs 合同。
- 验证状态: ok（README 抓取成功，HTTP 200）