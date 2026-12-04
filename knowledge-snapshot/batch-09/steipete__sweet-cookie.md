# steipete/sweet-cookie

- 来源: https://github.com/steipete/sweet-cookie
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: TypeScript 库 + CLI，从内联 payload 或本地 Chrome/Edge/Firefox/Safari 配置读取浏览器 cookie，输出 HTTP header 或浏览器兼容 cookie 对象；无原生 Node 插件依赖；支持 node:sqlite/bun:sqlite；平台解密走 macOS Keychain/Windows DPAPI/Linux keyring；提供 Chrome MV3 导出扩展。
- 用法: `npx @steipete/sweet-cookie example.com --inline-json '[...]' --format header`；库 `getCookies({url, inlineCookiesJson})` / `toCookieHeader(cookies)`；本地配置 `browsers:["chrome","firefox"]`、`chromeProfile: ALL_PROFILES`；Node ≥22。
- 限制: 排除 Chromium partitioned 与 Firefox partitioned/container cookie（无法保留隔离上下文）；Safari 仅 macOS；app-bound 加密场景需用扩展导出；Node 22.13+/pnpm 11.27 开发。
- 验证: README 安装/快速开始/来源表/隔离说明/扩展齐全，raw HEAD 200。