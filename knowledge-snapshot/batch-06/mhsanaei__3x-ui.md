# mhsanaei/3x-ui

- 来源: https://github.com/mhsanaei/3x-ui
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
管理 Xray-core 服务器的高级开源 Web 面板（X-UI 增强版），支持单 VPS 到多节点。多协议 inbound：VLESS、VMess、Trojan、Shadowsocks、WireGuard、AmneziaWG（内置抗 DPI 用户态 WireGuard）、TUIC v5（原生 Go QUIC）、Hysteria2、MTProto（FakeTLS）、HTTP、SOCKS、Dokodemo-door/Tunnel、TUN。传输：TCP/mKCP/WS/gRPC/HTTPUpgrade/XHTTP，TLS/XTLS/REALITY。单端口 fallback 多协议。per-client 管理：流量配额、到期、IP 限制、HWID 设备限制、周期续费、在线状态、分享链接/二维码/订阅。多节点管理、出站路由（WARP/NordVPN/PIA/负载均衡/链式代理）、内置订阅服务器（raw/JSON/Clash，按 UA 自选）、Telegram/Discord bot、RESTful API（可过期 token）、PWA、SQLite/PostgreSQL 双后端、Fail2ban、14 语言。

## 用法
- 安装: `bash <(curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)`；指定版本加 tag（如 v3.7.0）；dev 版 `dev-latest`
- 安装时生成随机用户名/密码/访问路径；`x-ui` 打开管理菜单
- 免交互: `XUI_NONINTERACTIVE=1`（cloud-init / Hetzner 模板见 deploy/）
- 数据库切换: `x-ui migrate-db --dsn "postgres://..."`，设 `XUI_DB_TYPE=postgres`
- Docker: `docker compose up -d`（SQLite）/ `--profile postgres`；Fail2ban 需 `--cap-add=NET_ADMIN`
- 文档: docs.sanaei.dev

## 限制
- README IMPORTANT：仅限个人使用，勿用于非法用途或生产环境。
- 平台广泛支持（Ubuntu/Debian/Fedora/CentOS/Alpine/Windows 等，amd64/arm64/armv5-7/s390x）。
- 隧道健康监控触发重启会掉全部客户端（默认关闭）。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL V3。