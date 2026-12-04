# lxf746/outlook-auto-register

- 来源: https://github.com/lxf746/outlook-auto-register
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 12. 批量注册 · 站点专用注册机（协议级 / 浏览器级）

## 能力
Microsoft Outlook 纯协议批量注册 + Web 控制台。纯 HTTP 协议（Fluent Web API + PX solver），无浏览器依赖。链路：OAuth PKCE → signup.live.com → CheckAvailableSigninName → risk/verify（含 PX metadata）→ captcha.run press/silent → CreateAccount → slt 登录 → proofs（外部 IMAP 恢复邮箱池 / Cloudflare catch-all）→ 邮件 OAuth。产出四段/六段 combo + SQLite 存储。运营：Web 控制台批次注册/实时 SSE 日志/干跑、SQLite 代理池（预检/成功率/sticky/轮换）、账号池测活、定时 refresh_token 续期+读信验证（Graph/Outlook REST/Thunderbird scope 多模式）。打码 captcha.run（兼容 CapSolver/EzCaptcha）。

## 用法
- 环境: Python 3.11+、住宅代理（country 与出口一致）、captcha.run API Key
- Web: `uvicorn main:app --host 0.0.0.0 --port 8890` → http://127.0.0.1:8890
- CLI 单号: `OUTLOOK_MAIL_TOKEN_MODE=login_exe python main.py --proxy 'gate:1000:user:pass-US-{sid}' --country US -v`
- CLI 批量: `python main.py --count 10 --concurrency 2 --country US --proxy '...' -v`
- 产出格式: graph 四段 / graph_recovery 六段（推荐）/ dual 六段

## 限制
- 必须住宅代理且地区匹配；并发建议 1–2，加 3–8 秒抖动，否则易触发 AADSTS7005106 riskBlock。
- 真实注册前须配恢复邮箱池，禁止默认 skip proofs。
- 仅供学习研究，遵守 Microsoft ToS，后果自负。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL-3.0。