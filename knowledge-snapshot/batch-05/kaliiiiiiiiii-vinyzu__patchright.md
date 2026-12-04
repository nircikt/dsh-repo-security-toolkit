# kaliiiiiiiiii-vinyzu/patchright

- 来源: https://github.com/kaliiiiiiiiii-vinyzu/patchright
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kaliiiiiiiiii-vinyzu/patchright/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Patchright 驱动仓库：Playwright 的修补且不可检测版本，可作为 Playwright 的直接替换。
- 修补要点：避免 `Runtime.enable` 泄漏（改用隔离 ExecutionContext）、禁用 `Console.enable`、调整命令行参数（加 `--disable-blink-features=AutomationControlled`，移除 `--enable-automation` 等）、修补通用泄漏。
- 支持与 Closed Shadow Roots 交互（含 XPath）。
- Stealth 验证通过：Brotector、Cloudflare、Kasada、Akamai、Shape/F5、Bet365、DataDome、Fingerprint.com、CreepJS、Sannysoft、Incolumitas、IPHey、Browserscan、Pixelscan。
- 仅修补 Chromium 系浏览器，不支持 Firefox/WebKit。

## 用法
- 本仓库为驱动，使用时配合 Python/NodeJS/.NET 包（见 patchright-python、patchright-nodejs、patchright-dotnet）。
- 提供 `.patch` 更新器展示补丁。
- 每版本对 Playwright 测试进行验证。

## 限制
- 许可证：Apache 2.0。
- README 声明仅用于教育目的，不保证、不承担任何责任。
- 存在已知 bug（Init Script shenanigans 等），部分 Playwright 测试不通过。
- 仅支持 Chromium。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
