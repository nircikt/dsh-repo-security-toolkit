# sarperavci/googlerecaptchabypass

- 来源: https://github.com/sarperavci/GoogleRecaptchaBypass
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:51+08:00
- 能力: 用 Python（DrissionPage，另有 selenium 分支）求解 Google reCAPTCHA 的脚本，主打音频验证码（比图片验证码更易程序化），号称 5 秒内求解。
- 用法: `pip install -r requirements.txt` + 安装 ffmpeg（`sudo apt-get install ffmpeg`）；`from DrissionPage import ChromiumPage; from RecaptchaSolver import RecaptchaSolver; driver=ChromiumPage(); RecaptchaSolver(driver).solveCaptcha()`；`test.py` 演示。
- 限制: 短时间求解过多会被 Google 封 IP，需节制或频繁换 IP；针对 Google reCAPTCHA，网站改版可能失效。
- 验证: HTTP 200，README 含安装/用法/工作原理与 demo gif。