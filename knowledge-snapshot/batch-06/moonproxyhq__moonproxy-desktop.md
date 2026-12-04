# moonproxyhq/moonproxy-desktop

- 来源: https://github.com/MoonProxyHQ/moonproxy-desktop
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
月神代理（MoonProxy）—— 跨平台、面向非技术用户的 FRP 桌面客户端，基于 Tauri v2 构建，支持 macOS 与 Windows。作为 fatedier/frp 的非官方桌面 GUI：配置生成、子进程生命周期、连接健康检查、实时流量监控、自动更新、托盘常驻开箱即用。特性：内置 frpc 二进制（Tauri sidecar，v0.69.1，无需单独安装 frp）；可视化管理 TCP/UDP/HTTP/HTTPS 代理规则，主页实时显示本地端口连通性；4 态一键启停（已停止/连接中/已连接/连接错误，以 frpc 自身证据为准）；实时流量监控（上下行速率曲线+连接数+累计流量）；端点健康轮询（3→24s 指数退避探测本地端口可达性）；系统托盘常驻、开机+静默启动；定时连接（按星期多选+起止时间，调度器每分钟热加载）；核心引擎自更新（从 frp 上游 Release 拉 frpc，SHA256 校验后原子替换）；应用本体自更新（tauri-plugin-updater）。

## 用法
- 下载 Releases：macOS（Apple Silicon/Intel DMG）、Windows x64 EXE
- 需要自备 frps 服务端（自建/社区公开/云函数）
- 源码构建: `pnpm install` → `pnpm sync:frpc` → `pnpm tauri dev/build`（依赖 Node.js、pnpm、Rust）
- macOS ad-hoc 签名未公证，首次右键→打开，或 `xattr -cr` 去除隔离属性

## 限制
- 与 frp 项目相互独立、非官方客户端；数据安全由 frp 协议保障（TCP/TLS/KCP、Token 自管）。
- 仅 macOS/Windows 桌面；不提供 frps 服务端。
- 建议每规则不同强 Token、开启 TLS、frps 白名单。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。