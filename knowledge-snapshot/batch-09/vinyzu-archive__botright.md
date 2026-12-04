# vinityu-archive/botright

- 来源: https://github.com/vinyzu-archive/botright
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 反浏览器检测爬虫框架（Python，Playwright 插件式，仅 async）。用本机真实 Chromium（推荐 Ungoogled Chromium）+ 自爬 chrome-fingerprints 伪造指纹；reCaptcha v3 ~0.9、CreepJS ~65%、DataDome/Cloudflare(Turnstile/Interstitial)/SannySoft/Fingerprint.com/IpHey 等通过；内置 CV/AI 打码（hCaptcha/reCaptcha/geeTest v3/v4 滑块/图标/九宫格/GoBang/IconCrush）。
- 用法: `pip install botright && playwright install`；`botright.Botright()` → `new_browser()` → `new_page()` 后照常 Playwright；文档 docs/index.rst。
- 限制: GPL-3.0（商用需公开源/许可/版权，无担保）；仅 async；打码成功率因类型而异；部分测试站过时。
- 验证: raw HEAD 200。