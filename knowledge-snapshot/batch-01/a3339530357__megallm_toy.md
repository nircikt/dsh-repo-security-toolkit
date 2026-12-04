# a3339530357/megallm_toy

- 来源 URL: https://github.com/a3339530357/megallm_toy
- 采集方式: web_fetch https://raw.githubusercontent.com/a3339530357/megallm_toy/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: MegaLLM 账号自动注册工具（Python）。临时邮箱自动获取、自动注册与邮箱验证码轮询、Playwright 自动绕过 Vercel Security Checkpoint（cookies 缓存复用，默认 30 分钟有效）、基于 Clash API 的代理池（自动拉节点、并发健康检查、故障剔除、状态持久化）、并发注册、邀请码池、重试、CSV 导出。
- 用法要点: `git clone` → `pip install -r requirements.txt` → `playwright install chromium`（或 uv sync）→ 配置 Clash External Controller → 编辑 config.json（email_base/api_base/account.password/clash.api_url/secret/local_proxy/proxy_pool/referral_pool/retry/email_polling/browser）→ `python main.py`。输出 accounts.csv、referral_pool.json、proxy_pool_state.json、browser_cookies.json。调试可设 browser.headless=false。
- 限制: 依赖 Clash 客户端与临时邮箱服务；首次请求常 4xx/5xx 需重试；仅供学习研究；cookies 30 分钟过期需重取。
- 验证状态: ok（README 完整抓取）