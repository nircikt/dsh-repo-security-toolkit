# nopechallc/nopecha-nodejs

- 来源: https://github.com/NopeCHALLC/nopecha-nodejs
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nopechallc/nopecha-nodejs/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:48+08:00
- 能力: NopeCHA 官方 Node.js 库，封装 NopeCHA API（服务端使用）。支持 reCAPTCHA v2/v3/Enterprise、FunCAPTCHA、AWS WAF、Text-based CAPTCHA；提供 solveRecognition（返回点击坐标）、solveToken（返回 token）、getBalance。
- 用法: `npm install nopecha`；设 `NOPECHA_API_KEY` 环境变量或 `configuration.apiKey`；`nopecha.solveRecognition({type,task,image_urls})` / `solveToken({type,sitekey,url})` / `getBalance()`。
- 限制: 仅服务端（客户端会泄露密钥）；需 NopeCHA 账号 API Key（付费额度）；绕过验证码仅供研究。
- 验证: 文档/源码分析（仅采集 README，未安装）。