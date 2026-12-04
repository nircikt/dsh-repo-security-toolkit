# rebrowser/rebrowser-patches

- 来源: https://github.com/rebrowser/rebrowser-patches
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:19+08:00
- 能力: 让 Puppeteer/Playwright 浏览器自动化不可检测的补丁集。修复 Runtime.Enable CDP 泄漏（Cloudflare/DataDome 检测点，addBinding/alwaysIsolated/enableDisable 三模式）、库名出现在堆栈、navigator.webdriver、自动化提示条、popup/IPC 等开关；提供 drop-in 替换包 rebrowser-puppeteer / rebrowser-playwright（npm alias 安装）；附 rebrowser-bot-detector 检测页。
- 用法: `npx rebrowser-patches@latest patch --packageName puppeteer-core`（还原 `unpatch`）；或 `npm install puppeteer@npm:rebrowser-puppeteer puppeteer-core@npm:rebrowser-puppeteer-core`；env 切换 `REBROWSER_PATCHES_RUNTIME_FIX_MODE=addBinding|alwaysIsolated|enableDisable|0`。
- 限制: 补丁脆弱、随上游源码变化可能失效；`npm install` 会覆盖补丁需重打；仅覆盖部分泄漏（不含 HeadlessChrome UA、canvas/WebGL 指纹、IP 信誉）；Windows 需 Git 的 patch.exe；免责声明要求合规使用。
- 验证: HTTP 200，README 含 before/after 截图与已测版本（puppeteer 25.16.0 / playwright 1.64.1）。