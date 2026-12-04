# denuitt1/mhr-cfw

## 元数据
- **仓库**: denuitt1/mhr-cfw
- **区间**: batch-03 第 94 个（84–125）
- **来源**: https://raw.githubusercontent.com/denuitt1/mhr-cfw/HEAD/README.md （HTTP 200，raw HEAD README 一次成功；含英文与波斯语版）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT

## 能力
- MHR-CFW：MITM 域名前置（Domain-Fronted）HTTP 中继 + Cloudflare Worker 出口的翻墙/代理方案，基于 MasterHttpRelayVPN 项目改造。
- 链路一（GAS + Cloudflare Worker Exit）：客户端 → 本地 Relay → Google/CDN Front → GAS（Google Apps Script）中继 → Cloudflare Worker → 出口；对网络 DPI 呈现为 `www.google.com`。
- 链路二：在链路一基础上 Worker 后接自托管 Upstream Forwarder（稳定出口 IP）→ 出口。
- 本地代理监听 `127.0.0.1:8085`，浏览器/系统代理指向它，流量经 Google 前置基础设施转发，真实目标隐藏在中继请求内。
- 可选稳定出口：Cloudflare Worker 出口 IP 不固定，会破坏 IP 绑定的验证码（Turnstile/reCAPTCHA/hCaptcha、cf_clearance）；Upstream Forwarder 是 VPS 上的薄代理（Node 18+，无依赖，需 Caddy/nginx TLS 前置），让 Worker 所有 fetch 走固定 IP。
- 配置项：`AUTH_KEY`（GAS 与 Worker 间鉴权）、`WORKER_URL`、`UPSTREAM_FORWARDER_URL`、`UPSTREAM_AUTH_KEY`、`UPSTREAM_FAIL_MODE`（closed/open）、`UPSTREAM_TIMEOUT_MS`、`forwarder_hosts`（限定仅部分主机走 VPS）、`bypass_hosts`。
- 支持 VM 内使用（网关 IP 代替 localhost）、局域网共享（portproxy + 防火墙规则）、CA 证书 `ca.crt` 安装说明（SSL 检查导致证书错误时）。
- 组件：`deploy/cloudflare-worker/worker.js`、`deploy/gas/Code.gs`、`deploy/upstream-forwarder/upstream_forwarder.js`、`run.bat`/`run.sh`、`config.json`。

## 用法
```bash
git clone https://github.com/denuitt1/mhr-cfw.git
cd mhr-cfw
pip install -r requirements.txt
# PyPI 不通可用镜像：pip install -r requirements.txt -i https://mirror-pypi.runflare.com/simple/ --trusted-host mirror-pypi.runflare.com
```
1. Cloudflare 创建 Worker，粘贴 `deploy/cloudflare-worker/worker.js`，改 `WORKER_URL`，部署。
2. Google Apps Script 新建项目，粘贴 `deploy/gas/Code.gs`，设置 `AUTH_KEY` 与 `WORKER_URL`，以 Web app 部署（Execute as: Me，Who has access: Anyone），复制 Deployment ID。
3. 运行 `run.bat`（Windows）/`run.sh`（Linux），首次进入向导输入 AUTH_KEY 与 Deployment ID，代理起在 127.0.0.1:8085。
4. 推荐 v2rayN 配置 socks5 代理，或 FoxyProxy 浏览器扩展；访问 ipleak.net 验证出口为 Cloudflare IP。
5. （可选）VPS 部署 Upstream Forwarder 获取稳定出口 IP，在 Worker 设置 UPSTREAM_FORWARDER_URL 等变量并重新部署。

## 限制
- 依赖 Google Apps Script 与 Cloudflare Worker 账号及配额；GAS/Cloudflare 条款需自行遵守，滥用可能封号。
- Worker 出口 IP 不固定（无稳定出口时验证码类站点会循环挑战）；需 Upstream Forwarder 或企业级静态出口才稳定。
- 本地代理为 MITM 设计（SSL 检查），需安装其 CA 证书，存在证书信任风险。
- 仅提供教育/测试/研究用途，README 含免责声明。
- Windows 需通过 run.bat 启动；Linux 用 run.sh。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未部署实测。
