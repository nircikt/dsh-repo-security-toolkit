# nopechallc/nopecha-scripts

- 来源: https://github.com/NopeCHALLC/nopecha-scripts
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nopechallc/nopecha-scripts/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: NopeCHA 官方示例脚本集合，演示用扩展/Python 库/Node 库绕过 CAPTCHA。核心两接口：Recognition（解图片/音频挑战，返回点击坐标/图中文字/音频转写）与 Token（无需浏览器直接返回解出的 token）。支持 reCAPTCHA v2/v3、hCaptcha、FunCAPTCHA、AWS WAF、Text、Cloudflare Turnstile、PerimeterX。
- 用法: 参考仓库示例脚本，结合 nopecha-python/nodejs/extension 与 NopeCHA API（developers.nopecha.com）。
- 限制: 需 NopeCHA API Key；绕过验证码仅供研究；为示例代码非成品工具。
- 验证: 文档/源码分析（仅采集 README）。