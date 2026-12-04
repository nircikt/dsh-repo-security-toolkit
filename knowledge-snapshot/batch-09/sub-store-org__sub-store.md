# sub-store-org/sub-store

- 来源: https://github.com/sub-store-org/sub-store
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 高级订阅管理器（QX/Loon/Surge/Stash/Egern/Shadowrocket）。订阅格式互转（SS/SSR/VMess/VLESS/Trojan/Hysteria/Hysteria2/TUIC/WireGuard/mieru/AnyTLS 等到 Clash.Meta/sing-box/Surge/Loon/QX/Stash 等）、订阅格式化（正则/地区/类型/脚本过滤、属性/flag/排序/重命名/删节点/域名解析操作）、多订阅合并、订阅托管与修改、Node 推送通知（Shoutrrr 多平台）、CORS 白名单。
- 用法: Node 部署 `pnpm i` 后 `SUB_STORE_BACKEND_API_PORT=3000 pnpm esbuild:dev`，`pnpm bundle:esbuild` 构建；前端用 sub.xream.eu.org；代理 App 用模块脚本重写；环境变量 SUB_STORE_CORS_ALLOWED_ORIGINS / SUB_STORE_PUSH_SERVICE。
- 限制: AGPL-3.0；`sub.store` 非官方公有域名，需 hosts 映射 127.0.0.1 防泄漏；推送不支持 matrix/smtp；Vercel 前端受限。
- 验证: README 功能/部署/域名安全/CORS/推送齐全，raw HEAD 200。