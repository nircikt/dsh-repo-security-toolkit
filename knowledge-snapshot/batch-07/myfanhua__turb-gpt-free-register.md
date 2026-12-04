# myfanhua/turb-gpt-free-register

- 来源: https://github.com/myfanhua/turb-gpt-free-register
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/myfanhua/turb-gpt-free-register/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:19+08:00
- 能力: ChatGPT/OpenAI 账号批量自动注册 + Codex OAuth 授权工具（基于 gpt-free-register 改造）。支持 5 种注册驱动（protocol 纯协议 curl_cffi/wreq+Sentinel/PoW、roxy 指纹浏览器、cloak CloakBrowser、browser_use 云端、skyvern），多邮箱来源（Outlook 池/Cloudflare 域名/Worker 临时邮箱/IMAP/GPTMail/MailCode/Remail/MailNest），接码平台（GrizzlySMS/Tiger/L/H），本地 WebUI + CLI，SQLite 存储，浏览器流量/JS 覆盖率统计与省流量模式。
- 用法: Python 3.10+/Node18+，venv 安装 requirements；`./webui.sh start` 起 WebUI（默认 127.0.0.1:5000，需 WEBUI_AUTH_CODE）；或 `python main.py -n 10 --workers 3`；配置 config/*.py 或 .env（API Key 放 .env）。
- 限制: 批量注册/接码/绕过风控，违反 OpenAI ToS，仅供研究；需代理与邮箱/接码资源；MIT。
- 验证: 文档/源码分析（仅采集 README，未运行）。