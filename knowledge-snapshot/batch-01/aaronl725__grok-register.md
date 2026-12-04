# aaronl725/grok-register

- 来源 URL: https://github.com/aaronl725/grok-register
- 采集方式: web_fetch https://raw.githubusercontent.com/aaronl725/grok-register/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: Grok 注册自动化工具（Python 3.9+ + Chromium/Chrome），GUI/CLI/WebUI 三入口共用同一注册核心。五种邮箱来源（DuckMail/YYDS/Cloudflare 临时邮箱/Cloud Mail/Outlook 邮箱池）、可选 1–8 线程并发、direct/single/pool 代理模式（混合 HTTP/HTTPS/SOCKS/VLESS/VMess/Trojan/Hysteria2/TUIC/Shadowsocks，高级协议需 sing-box）、SSO 风控筛查（botFlagSource/policy=deny）、grok2api token 入池（本地/远端）、CPA/xAI OIDC 导出（默认开）、pending 恢复、健康检查、账号重新认证。
- 用法要点: 安装依赖 → 复制 config.example.json 为 config.json（最小配置 duckmail）→ GUI `python grok_register_ttk.py` / CLI `python grok_register_ttk.py cli`（输入 start）/ WebUI（构建 frontend 后 `python -m web.server`，127.0.0.1:8092）。Docker `docker compose up -d --build`。恢复 `python grok_register_ttk.py retry-pending <file>`。单账号流程：打开注册页→创建邮箱提交→取码填写→资料→SSO cookie→可选 NSFW→风控筛查→保存→可选 grok2api→默认 CPA/OIDC。
- 限制: 需真实浏览器与可访问邮箱 API 的网络；高级协议需本地 sing-box；WebUI 显示代理凭据勿暴露公网；Docker 仅 WebUI 无 GUI、仅验证 AMD64；仅供研究测试，需遵守目标站条款。
- 验证状态: ok（README 完整抓取）