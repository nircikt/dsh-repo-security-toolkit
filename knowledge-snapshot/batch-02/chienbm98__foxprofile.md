# chienbm98/foxprofile

- 来源 URL: https://github.com/chienbm98/foxprofile
- 采集方式: web_fetch https://raw.githubusercontent.com/chienbm98/foxprofile/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 免费开源反检测浏览器 profile 管理器（自托管，GoLogin/GPM 替代）；每 profile 独立指纹/ cookie/代理/时区/语言；双引擎 Camoufox(Firefox) 与 Chrome(fingerprint-chromium)；持久指纹、时区/locale 随出口 IP、Check IP 多源比对、cookie 导入导出（Cookie-Editor/Netscape）、profile ZIP 导入导出、批量操作、REST API(Swagger)、MCP server（AI agent 驱动浏览器）、server 模式 + web 面板远程看屏、EN/VI UI。
- 用法要点: Python3.10+；`git clone` → venv → `pip install -r requirements.txt` → `python -m camoufox fetch` → `python -m src.main`（API `127.0.0.1:8000`，docs `/docs`）；server `python -m src.server [--host 0.0.0.0]`（非本机需 `FOXPROFILE_API_TOKEN` 24+ 字符）；Chrome 引擎 `python -m chrome_engine fetch`；MCP `claude mcp add --transport http foxprofile http://127.0.0.1:8000/mcp`；配置 `.env`。
- 限制: Chrome 引擎字体来自本机、无 Widevine、落后数版本、代理下 WebRTC 无 UDP；`camoufox_data/` 含登录 cookie 禁提交；多账号可能违反平台条款。
- 验证状态: ok（README 抓取成功，HTTP 200）