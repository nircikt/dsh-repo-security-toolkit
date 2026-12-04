# 2captcha/2captcha-python

- 来源 URL: https://github.com/2captcha/2captcha-python
- 采集方式: web_fetch https://raw.githubusercontent.com/2captcha/2captcha-python/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 2Captcha 打码 API 的 Python 客户端（同步 TwoCaptcha + 异步 AsyncTwoCaptcha）。支持几乎所有验证码类型：Normal/Audio/Text、reCAPTCHA v2/v3、FunCaptcha、GeeTest/v4、Yandex Smart、Lemin、Cloudflare Turnstile、Amazon WAF、KeyCaptcha、atbCAPTCHA、Capy、Grid/Canvas/ClickCaptcha/Rotate、MTCaptcha、Friendly Captcha、Cutcaptcha、Tencent、DataDome、VKImage/VKCaptcha、CaptchaFox、Prosopo、Temu、CyberSiARA、Altcha、Binance、Yidun、Hunt、Alibaba、TSPD、Basilisk、Drag&Drop、Imperva 等；支持 send/get_result 手动提交轮询、balance、report、代理、回调、异步并发。
- 用法要点: `pip3 install 2captcha-python`；`from twocaptcha import TwoCaptcha; solver = TwoCaptcha('API_KEY')`；`solver.recaptcha(sitekey=..., url=...)` 等返回 token/坐标；配置项 server/softId/callback/defaultTimeout/pollingInterval；异步用 AsyncTwoCaptcha + asyncio.gather 并发；异常用 try/except（Validation/Network/Api/Timeout）。
- 限制: 付费第三方打码服务，需 API Key 与余额；DataDome/VK/Imperva 等需住宅代理；Friendly Captcha 需阻断 widget 加载；结果依赖 2captcha 服务可用性。
- 验证状态: ok（README 完整抓取）