# hiddify/hiddify-manager

- 来源: https://github.com/hiddify/hiddify-manager
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hiddify/hiddify-manager/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:22+08:00
- 能力: 免费开源抗审查面板（Hiddify Manager），装在自己服务器上运行多用户 VPN/代理服务，20+ 协议（Reality、Telegram 代理 MTProxy FakeTLS、VLESS/VMess/Trojan/Shadowsocks2022/ShadowTLS/Hysteria2/TUIC/WireGuard/AnyTLS/Snell/Naive/Mieru/SSH/xHTTP/gRPC/WebSocket/HTTPUpgrade、DNS 隧道 VayDNS/Slipstream/MasterDnsVPN），针对伊朗/中国/俄罗斯的重度审查环境调优，被 Xray 官方收录。Xray+sing-box 双核心智能路由；28 语言 Admin V2 面板；用户管理（限额/续期/三角色）；用户个人页（用量/QR/一键导入）；Telegram bot；多服务器节点；工具（配置测试、干净 IP 扫描、Reality 域名扫描、WARP、防火墙、DoH）。
- 用法:
  - 需 VPS：Ubuntu 22.04/24.04/26.04（amd64/arm64），≥1GB RAM、1 核、10GB 存储
  - 一键安装: `bash <(curl https://i.hiddify.com/release)`，结束后打开 admin link 完成快速设置并添加首个用户
  - 客户端: 推荐 Hiddify app；教程在 hiddify.com/manager
- 限制: 需自备服务器；协议可用性依赖部署形态（直连/CDN/中继）；社区驱动项目，靠捐赠运营。
- 验证: README 含快速安装、功能特性、协议清单、教程链接与致谢，内容详尽自洽。
- 验证状态: 文档/源码分析