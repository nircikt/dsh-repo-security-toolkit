# 知识卡片：xhossein/pypasser

- 来源：https://raw.githubusercontent.com/xhossein/pypasser/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
PyPasser：免费开源的 Python CAPTCHA 求解与反爬挑战清除库，无付费 API。纯 HTTP 求解：reCAPTCHA V3、GeeTest V4（8 种风险类型）、Lemin Cropped、ARCaptcha、ArvanCloud 插页；需浏览器的用 Patchright/Playwright 驱动：reCAPTCHA V2（含 Vosk 离线语音）、Cloudflare Turnstile、反爬墙（cf_clearance cookie 清除）。

## 用法要点
- 安装：`pip install PyPasser`；能力扩展 `pip install "PyPasser[stealth,speech]"` / `[...,vision]` / `[all]`；浏览器求解需 `patchright install chromium`。
- 纯 HTTP：`lemin.solve(captcha_id=..., domain=...)`、`geetest.v4.solve(..., risk_type="auto")`、`recaptcha.v3.solve(anchor_url)`。
- 浏览器：`turnstile.solve(page)`、`cloudflare.solve(page, timeout=60)`，再用 httpx 带 cookie/UA 复用。
- 本地基准：`python benchmark/run.py`、`python benchmark/run_async.py`；文档 xhossein.github.io/PyPasser。

## 限制
- 许可证 MIT。
- README 附免责声明：仅用于教育/研究与授权测试，使用者自负合规责任。
- 依赖第三方验证码服务/浏览器，可用性与识别率受上游影响。
- 未在本机安装/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。