# jungley8/subconverter-ng

- 来源: https://github.com/jungley8/subconverter-ng
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jungley8/subconverter-ng/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 用 Go 重写的现代化订阅转换工具，保持与原版 subconverter 相同的 URL 接口，可直替换。
- 面向 Clash.Meta (mihomo) 及现代客户端标准，第一时间支持新协议。
- 协议覆盖：Shadowsocks、SSR、VMess、VLESS（含 Reality/XTLS-Vision、XHTTP/HTTPUpgrade）、Trojan、Hysteria v1/v2、TUIC v4/v5、AnyTLS、Snell、ShadowTLS、SSH、naive、Mieru、MASQUE、TrustTunnel、AmneziaWG、SOCKS5、WireGuard。
- 全格式订阅源解析：Clash YAML、sing-box JSON、Surge conf、Base64 分享链接，兼容 Hiddify。
- 内置 Web 界面与订阅管理（本地订阅库、到期预警、流量重置日、批量转换、JSON 备份）。
- 多输出 target：clash/singbox/surge/shadowrocket/quanx/loon/v2ray/mixed。
- 安全：SSRF/DNS Rebinding 防御、Token 脱敏、失败返回 424/422 防订阅投毒。
- 并发韧性：SingleFlight、内存缓存上限、响应流控（10MB）。
- 可观测性：log/slog、健康探针、优雅停机、API Token 准入。
- 节点处理：去重、过滤、追加类型、Tailscale 直连、正则重命名、emoji 增删。
- 两种形态：HTTP 服务守护进程 + CLI 单次离线转换，单静态二进制。
- 多架构：Linux/macOS/Windows 及 OpenWrt（MIPS/MIPSLE/ARMv7）。

## 用法
- 预编译：下载 Releases 二进制，`./subconverter-ng serve --listen :25500`。
- Docker：`docker run -d -p 25500:25500 ghcr.io/jungley8/subconverter-ng:latest`。
- CLI：`./subconverter-ng convert --url <订阅> --config ./rules.ini -o clash.yaml`。
- 接口：`/sub`、`/flushcache`、`/config-presets`、`/healthz`、`/readyz`、`/version`、`/`（Web UI）。
- 环境变量：`SUBNG_LISTEN`、`SUBNG_PROXY`、`SUBNG_FLARESOLVERR_URL`、`SUBNG_API_TOKEN` 等。

## 限制
- 许可证：GPL-3.0-or-later。
- 面向订阅转换场景，不代理流量本身。
- 内核解析以 Clash.Meta 字段为中介，不支持的目标格式协议/规则会被跳过并记日志。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
