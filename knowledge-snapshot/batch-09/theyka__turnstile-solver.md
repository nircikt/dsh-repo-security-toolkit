# theyka/turnstile-solver

- 来源: https://github.com/theyka/turnstile-solver
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 基于 patchright 的 Cloudflare Turnstile 验证码求解器。多线程、API 集成、多浏览器（chromium/chrome/msedge/camoufox）、自定义配置与日志；提供 REST 接口 `/turnstile?url=&sitekey=` 返回 task_id，`/result?id=` 取 value；Docker 镜像（RDP 3389 + API 5000）。
- 用法: venv + `pip install -r requirements.txt`，`python -m patchright install chromium`，`python api_solver.py`（参数 --headless/--useragent/--browser_type/--thread/--host/--port/--proxy）；Docker `theyka/turnstile_solver:latest`（root/root RDP）。
- 限制: CC BY-NC 4.0；仅供本人/学习，作者不担责（API 封禁/IP 封）；需自备代理 proxies.txt。
- 验证: README 安装/参数/API/Docker 齐全，raw HEAD 200。