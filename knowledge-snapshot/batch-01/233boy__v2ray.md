# 233boy/v2ray

- 来源 URL: https://github.com/233boy/v2ray
- 采集方式: web_fetch https://raw.githubusercontent.com/233boy/v2ray/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: V2Ray 一键安装 & 管理脚本（v4.21）。多配置同时运行为核心；一条命令完成添加/更改/查看/删除；自动化 TLS；屏蔽 BT、屏蔽中国 IP；用 API 操作；兼容 V2Ray 命令；支持全部常用协议：Shadowsocks、VMess(TCP/mKCP/QUIC/WS/H2/gRPC-TLS)、VLESS(WS/H2/gRPC-TLS)、Trojan(WS/H2/gRPC-TLS)、动态端口；一键 BBR、改伪装网站、改端口/UUID/密码/域名/路径/加密/SNI 等。
- 用法要点: `v2ray help` 查看帮助；`v2ray add [protocol] [args|auto]` 添加；`v2ray change [name] [option] [args|auto]` 更改；`v2ray info [name]` 查看；`v2ray del [name]` 删除（无确认，谨慎）；`v2ray start/stop/restart`；`v2ray update`；`v2ray bbr` 启用 BBR。文档 https://233boy.com/v2ray/v2ray-script/。
- 限制: 面向 V2Ray（非 Xray/sing-box 全功能）；del/ddel 直接删除无确认；需服务器环境；脚本锁定版本 v4.21。
- 验证状态: ok（README 完整抓取）