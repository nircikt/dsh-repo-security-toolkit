# kaliiiiiiiiii-vinyzu/patchright-python

- 来源: https://github.com/kaliiiiiiiiii-vinyzu/patchright-python
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kaliiiiiiiiii-vinyzu/patchright-python/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Patchright 的 Python 包，Playwright 的修补且不可检测版本，drop-in 替换。
- 继承驱动仓库的补丁：避免 Runtime.enable、禁用 Console、调整命令行参数、修补通用泄漏、Closed Shadow Roots 支持。
- Stealth 通过 Brotector、Cloudflare、Kasada、Akamai、DataDome、Fingerprint.com、CreepJS 等检测。
- 扩展 API：`evaluate`/`evaluate_handle`/`evaluate_all` 增加 `isolated_context` 参数（选择 Main/Isolated 执行上下文，默认 True）。
- 仅支持 Chromium 系浏览器。

## 用法
- 安装：`pip install patchright`；`patchright install chromium`。
- 使用：`from patchright.sync_api import sync_playwright`，与 Playwright 用法一致。
- 最佳实践：使用真实 Chrome（`channel="chrome"`）、`headless=False`、`no_viewport=True`，不添加自定义 header/UA。
- 异步：`from patchright.async_api import async_playwright`。

## 限制
- 许可证：Apache 2.0。
- README 声明仅用于教育目的，不承担任何责任。
- 仅 Chromium，不支持 Firefox/WebKit；存在已知 bug。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
