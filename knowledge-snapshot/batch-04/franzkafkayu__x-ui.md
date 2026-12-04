# franzkafkayu/x-ui

- 来源: https://github.com/franzkafkayu/x-ui
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/franzkafkayu/x-ui/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:18+08:00
- 能力: 基于 xray 的单端口多用户、多协议 Web 可视化面板（“究极缝合怪”）。支持 vmess/vless/trojan/shadowsocks/shadowsocks2022/dokodemo-door/socks/http，传输 http/tcp/ws/grpc/kcp/quic；流量统计与限额、到期限制、设备监控、自定义 xray 配置模板、HTTPS 面板、一键 SSL 申请续签、Telegram bot 通知与控制。
- 用法:
  - 一键安装: `bash <(curl -Ls https://raw.githubusercontent.com/FranzKafkaYu/x-ui/master/install.sh)`（英文版 install_en.sh，可指定版本号）
  - 管理: 键入 `x-ui` 进入菜单（安装/更新/卸载/重置/端口/启停/状态/日志/自启/BBR/SSL）
  - 内存 128MB 起、推荐 256MB+；OS: CentOS7+/Ubuntu16+/Debian8+
- 限制: 项目已闭源（介意者勿用），仅供个人学习交流、勿用于生产或非法用途；需 bash 环境与正常网络。
- 验证: README 含功能介绍、安装命令、快捷菜单、配置要求、变更记录，内容完整。
- 验证状态: 文档/源码分析