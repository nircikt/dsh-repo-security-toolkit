# seleniumbase/seleniumbase

- 来源: https://github.com/seleniumbase/SeleniumBase
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:51+08:00
- 能力: Python 浏览器自动化与 E2E 测试框架。常规模式（BaseCase/pytest、SB 上下文管理器、Driver 管理器）+ 隐身模式 CDP Mode（绕过 bot 检测/Cloudflare Turnstile，支持 Chromium/Chrome-for-Testing/Edge/Brave）、Stealthy Playwright、UC Mode、`sb.solve_captcha()`；200+ 示例、Recorder 录制生成测试、Dashboard/报告/截图、代理（含 SOCKS4/5）、User-Agent 修改、iframe/多标签/jQuery/延迟断言、 tours、图表、MCP 服务器、翻译等。
- 用法: `pip install seleniumbase`；`from seleniumbase import SB; with SB(uc=True) as sb: sb.goto(...)`；或 `from seleniumbase import sb_cdp; sb=sb_cdp.Chrome()`；pytest 加 `--uc`/`--demo`；CLI `seleniumbase`/`sbase`。
- 限制: MIT；隐身/绕过能力面向测试与抓取，须合规使用；部分高级特性依赖 Chromium 系浏览器。
- 验证: HTTP 200，README 含多模式示例、安装与 CLI 帮助。