# djylb/nps

- 来源: https://github.com/djylb/nps
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: NPS Enhanced —— 基于 ehang-io/nps 的增强版 NAT 穿透与反向代理系统，带 Web 管理界面；支持 TCP/UDP 转发、HTTP/HTTPS 反向代理、HTTP/SOCKS5 代理、P2P、Proxy Protocol、HTTP/3，服务端/客户端连接支持 TLS/QUIC/WSS，含加密传输、流量限制、访问过期控制、证书管理与续期。
- 用法: Docker 部署（duan2001/nps 服务端、duan2001/npc 客户端）或 Linux/Windows 安装脚本；服务端编辑 nps.conf，客户端用 Web UI 生成的 -launch 命令连接；详细配置见 d-jy.net/docs/nps/。
- 限制: 需要服务端 vkey 与监听配置；客户端可同时连接多服务器；依赖外部镜像与文档站点；Web UI 需自行设置管理凭据避免未授权访问。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “NPS Enhanced ... NAT traversal and reverse proxy system with Web UI”。
