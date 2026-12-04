# gdy666/lucky

- 来源: https://github.com/gdy666/lucky
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/gdy666/lucky/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:20+08:00
- 能力: 面向个人/家庭网络的一体化网络工具，Web 管理界面。DDNS、Web 反代/重定向/静态站点、TCP/UDP 端口转发、SSL 证书签发续签；NAT 穿透（STUN/Cloudflared/FRP）；文件存储（WebDAV/Samba/FTP/FileBrowser/DLNA/Rclone）；设备自动化（WOL/定时任务/Docker 管理/Web 终端）；安全（IP 过滤/安全组/Coraza WAF/第三方认证/Passkey）；集中日志与配置备份恢复。
- 用法:
  - 安装: 按官方安装方式选 release 包（Linux/Windows/macOS/路由器/OpenWrt/NAS/Docker）
  - Docker: `docker run -d --name lucky --restart=always --net=host -v /root/luckyconf:/app/conf gdy666/lucky:v3`
  - 默认管理地址 `http://DEVICE_IP:16601`，默认账号/密码 `666`（登录后立即修改）
- 限制: 本仓库开源源码仅覆盖到 1.4.10，后续版本未开源、与仓库历史源码不同，不应称其为开源；功能随 build/平台/运行环境而异；上报版本/OS/架构/随机设备标识；勿暴露 Docker socket、Web 终端与文件服务。
- 验证: README 含功能表、安装、Docker 示例、快速上手、安全隐私说明与文档链接，内容完整。
- 验证状态: 文档/源码分析