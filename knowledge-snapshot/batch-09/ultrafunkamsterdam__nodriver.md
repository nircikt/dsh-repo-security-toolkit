# ultrafunkamsterdam/nodriver

- 来源: https://github.com/ultrafunkamsterdam/nodriver
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 异步 Python 浏览器自动化/爬虫库，undetected-chromedriver 的官方继任者。无 webdriver/selenium，直接 CDP 通信（更强 WAF 抗性、全异步）；每次全新 profile 退出清理；cookie 存取；`tab.find/find_all/select/select_all/xpath`（含 iframe、按文本最佳匹配、可作等待条件）；`tab.cf_verify()` 点 Cloudflare 复选框；可连运行中 chrome debug；支持 chromium/chrome/edge/brave；expert 模式。
- 用法: `pip install nodriver`；`import nodriver as uc; browser = await uc.start(); page = await browser.get(url)`；`uc.loop().run_until_complete(main())`；Config 对象定制。
- 限制: 需本机装浏览器（无头用 Xvfb）；README 无正式 license 声明；反检测非万能。
- 验证: raw HEAD 200。