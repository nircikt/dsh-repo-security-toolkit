# msojocs/fiddler-everywhere-enhance

- 来源: https://github.com/msojocs/fiddler-everywhere-enhance
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/msojocs/fiddler-everywhere-enhance/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:18+08:00
- 能力: Fiddler Everywhere 的本地增强/激活补丁工程。通过 fe-tool 解包 app.asar、注入 server/index.js（挂钩 Electron 启动/窗口/页面加载并起 5678 本地 HTTP 服务伪造 users/token/配额响应）、替换 System.Linq.dll 使响应签名公钥白名单匹配、替换原生库绕过授权校验，实现离线「激活」与可选中文翻译。
- 用法: 从 Releases 下载 fe-tool，`fe-tool.exe -version latest`（自动写 hosts）；或手动删 libfiddler/fiddler 原生库→放 Yui-patch 的 yui-fiddler-*.dll/.so/.dylib→解包 app.asar→替换 System.Linq.dll→把 server/index.js 插到 main.js 最前→复制 server/file→hosts 加 `127.0.0.1 api.getfiddler.be` 与 `identity.getfiddler.be`。
- 限制: 破解/绕过授权，仅供学习；修改 token.json 邮箱会被视为新用户致原快照失效；完整性每 15 分钟校验，需保留恢复逻辑；macOS 未验证可能需重签名。
- 验证: 文档/源码分析（仅采集 README，未对目标软件打补丁）。