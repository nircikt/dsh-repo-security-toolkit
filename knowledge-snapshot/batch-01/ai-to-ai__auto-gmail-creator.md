# ai-to-ai/auto-gmail-creator

- 来源 URL: https://github.com/ai-to-ai/auto-gmail-creator
- 采集方式: web_fetch https://raw.githubusercontent.com/ai-to-ai/auto-gmail-creator/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 批量自动注册 Google/Gmail 账号的 Python 脚本（Selenium + webdriver-manager 自动装驱动 + selenium-wire）。用 sms-activate.org API 做手机验证（单号约 5 个 Gmail），支持 Chrome/Firefox 切换、自动/手动用户信息生成（User.csv，AUTO_GENERATE_UERINFO 自动生成 john.doe12345@gmail.com）、SOCKS5 代理、headless、自定义 profile/incognito。成功生成 Created.txt。
- 用法要点: 装 Python 3.x → `pip install -r requirements.txt` → `python app.py`；编辑 User.csv（First/Last/password/Birthday/Username）；切换 Firefox 注释 Chrome 两行；代理取消 SOCKS_PROXY 注释；`pip install webdriver-manager -U` 升级。
- 限制: 依赖 sms-activate.org 账号与余额、代理；易被反检测拦截（作者有私有 stealth webdriver 不公开）；2023 年代码可能失效；仅供学习/营销自动化研究。
- 验证状态: ok（README 完整抓取）