# cloudflare/cloudflared

- 来源 URL: https://github.com/cloudflare/cloudflared
- 采集方式: web_fetch https://raw.githubusercontent.com/cloudflare/cloudflared/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Cloudflare Tunnel 命令行客户端（隧道守护进程），把 Cloudflare 网络流量代理到源站，无需在防火墙开洞；`cloudflared tunnel` 代理到 HTTP/WebSocket 源站，`cloudflared access` 访问受 Tunnel 保护的 L4（TCP，如 SSH/RDP）源站；TryCloudflare 快速试用；WARP 客户端可访问私有源站。
- 用法要点: 安装（macOS Homebrew/二进制、Linux deb/rpm、Docker `cloudflare/cloudflared`、Windows、源码 `make cloudflared`）；先决条件：Cloudflare 账户加站点并改 NS；`cloudflared tunnel help` / `cloudflared access help`；文档 developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel。
- 限制: 需 Cloudflare 账户与域名（私有路由等少数场景例外但仍需）；仅支持最近一年内版本（更旧可能引入破坏性变更）；构建需 Go>=1.27.4 + GNU Make + capnp。
- 验证状态: ok（README 抓取成功，HTTP 200）