# lxf746/any-auto-register

- 来源: https://github.com/lxf746/any-auto-register
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 12. 批量注册 · 站点专用注册机（协议级 / 浏览器级）

## 能力
11+ AI 平台账号自动化注册与管理，协议 / 浏览器双模式，Mac/Windows 桌面版一键启动。平台：ChatGPT / Cursor / Kiro / Trae.ai / Tavily / Grok / Blink / Cerebras / OpenBlockLabs / Windsurf + Anything 通用适配器。邮箱 9 通道（MoeMail/Cloudflare 自建/Laoudo/DuckMail/Testmail/Freemail/TempMail.lol/Temp-Mail Web/DuckDuckGo Email）；验证码 YesCaptcha/2Captcha/本地 Camoufox Solver；接码 SMS-Activate/HeroSMS；执行模式 协议/Headless/Headed；本地 TOTP 2FA。运营：生命周期检测+Token 续期+Trial 预警、风险中心、成功率归因与仪表盘、任务队列、代理池（静态加权+API 提取+旋转网关）、Any2API 联动推送、导出 JSON/CSV/CPA/Sub2API 等。插件化架构（平台/邮箱/验证码/接码/代理热插拔）。后端 FastAPI+SQLite，前端 React+TS+Vite，HTTP 用 curl_cffi，浏览器 Playwright/Camoufox，桌面 Electron+Nuitka。

## 用法
- 桌面版: 下载 .dmg/.exe → 启动 → 输入激活码（加群获取）→ 选平台 → 配邮箱 → 注册
- Docker: `docker compose up -d`（Web UI 8000 / noVNC 6080 / Solver 8889）
- 源码: Python 3.11+/Node 18+，`pip install -r requirements.txt`，`npm run build`，`uvicorn main:app --port 8000`

## 限制
- 桌面版需激活码；源码版部分高级控制随桌面版发布。
- 仅供学习研究，需遵守目标平台 ToS，后果自负。
- 验证码/代理/邮箱质量决定成功率；住宅代理通过率更高。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 AGPL-3.0。