# ginuerzh/gost

- 来源: https://github.com/ginuerzh/gost
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/ginuerzh/gost/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:20+08:00
- 能力: GO 语言实现的安全隧道（GO Simple Tunnel v2）。多端口监听、多级转发代理链；支持 HTTP/HTTPS/HTTP2/SOCKS4(A)/SOCKS5 代理协议、Web 代理探测防御、多种隧道类型、SOCKS5 TLS 加密、Tunnel UDP over TCP、TCP/UDP 透明代理、本地/远程端口转发、Shadowsocks、SNI 代理、权限控制、负载均衡、路由控制、DNS 解析/代理、TUN/TAP。加密：HTTPS/HTTP2 TLS、SOCKS5 tls/tls-auth、Shadowsocks、内置 TLS 证书与证书锁定。
- 用法:
  - 二进制: releases 下载；源码: `git clone ... && cd gost/cmd/gost && go build`；Docker: `docker run --rm ginuerzh/gost -V`；brew/snap 亦可
  - HTTP/SOCKS5 代理: `gost -L=:8080`；带认证: `gost -L=admin:123456@localhost:8080`
  - 代理链: `gost -L=:8080 -F=quic://... -F=socks5+wss://...`
  - 端口转发: `gost -L=tcp://:2222/192.168.1.1:22`、`gost -L=udp://:5353/192.168.1.1:53?ttl=60`
- 限制: 已进入维护阶段、不再增加新功能；本仓库被 go-gost/gost 取代（v3 见 gost.run，v2 见 v2.gost.run）；UDP 转发经代理链时末端须为 gost SOCKS5；QUIC/KCP 只能作代理链首节点。
- 验证: README 含特性、安装、快速上手（各协议/转发/加密示例）、文档链接，内容详尽。
- 验证状态: 文档/源码分析