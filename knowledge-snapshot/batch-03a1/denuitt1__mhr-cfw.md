# denuitt1/mhr-cfw

- 来源 URL: https://github.com/denuitt1/mhr-cfw
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/denuitt1/mhr-cfw/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: MITM 域前置（domain-fronted）HTTP 中继 + Cloudflare Worker 出口的代理工具。链路：Client → Local Relay → Google/CDN Front → GAS(Google Apps Script) Relay → Cloudflare Worker → Exit，对网络 DPI 只显示 `www.google.com`，真实目的地隐藏在中继请求内；可选链路在 Worker 后追加自托管上游转发器以获得稳定出口 IP。本地 HTTP 代理监听 `127.0.0.1:8085`，含 SSL 检查与随附 `ca.crt`；支持 VM（`10.0.2.2` 网关）与局域网共享（含 Windows `netsh` 端口转发）。可选 upstream forwarder（Node 18+，无依赖）解决 Cloudflare Worker 出口 IP 逐请求轮换导致 CAPTCHA token 失效、`cf_clearance` 无法保持的问题，支持 `forwarder_hosts` 按主机限定走 VPS。
- 用法要点: `pip install -r requirements.txt`（PyPI 不通可用镜像 `-i https://mirror-pypi.runflare.com/simple/`）；部署 Cloudflare Worker（把 `deploy/cloudflare-worker/worker.js` 内容粘贴，设 `WORKER_URL`）+ Google Apps Script（粘贴 `deploy/gas/Code.gs`，设 `AUTH_KEY` 与 `WORKER_URL`，以 Web app 部署并复制 Deployment ID）；`run.bat`(Windows)/`run.sh`(Linux) 启动，首次运行向导输入 `AUTH_KEY` 与 Deployment ID，看到 `127.0.0.1:8085` 即成功；用 v2rayN 配 socks5 或 FoxyProxy；`ipleak.net` 验证出口为 Cloudflare IP；可选部署 `deploy/upstream-forwarder/upstream_forwarder.js` 并在 Worker 设 `UPSTREAM_FORWARDER_URL`/`UPSTREAM_AUTH_KEY`/`UPSTREAM_FAIL_MODE`/`UPSTREAM_TIMEOUT_MS`。
- 限制: 依赖 Google Apps Script 与 Cloudflare Worker 账号、配额及各自条款（违规可能被停号/封禁）；Cloudflare Worker 出口 IP 不稳定，需稳定出口时须自备 VPS 转发器；MITM 需安装 `ca.crt`，VM/局域网共享时证书信任需自行处理；仅教育/测试/研究用途声明；基于 MasterHttpRelayVPN，许可 MIT。
- 验证: README 抓取成功 HTTP 200，含工作原理图、完整部署步骤、可选转发器说明与免责条款。
- 验证状态: ok（README 抓取成功，HTTP 200）
