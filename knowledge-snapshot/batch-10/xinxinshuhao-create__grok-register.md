# 知识卡片：xinxinshuhao-create/grok-register

- 来源：https://raw.githubusercontent.com/xinxinshuhao-create/grok-register/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
grok-register：x.ai（Grok）自动化账号注册工具包，含 SSO token 提取、OAuth Device Flow 铸币、自动补货守护进程，供 API 网关集成。模块：注册引擎 `grok.py`（curl_cffi，支持 YesCaptcha 解 Turnstile）、SSO→CPA 铸币 `sso_to_cpa.py`（PKCE）、设备流铸币 `device_mint.py`、补货守护 `auto_replenish.py`、token 刷新守护 `token_daemon.py`、重铸 `remint_oauth.py`、本地 Turnstile 求解 `turnstile_solver_local.py`、CloakBrowser 求解 `cloakbrowser_solver.py`、多邮箱服务 `email_service.py`。

## 用法要点
- 前置：Python 3.12+、uv、YesCaptcha API key、邮箱服务账号、运行中的 grok2api。
- 安装：`git clone` → `uv sync` → `cp .env.example .env` 填 key → `mkdir -p keys` → `uv run python grok.py`。
- 关键配置：`YESCAPTCHA_KEY`、`EMAIL_PROVIDER`（luckmail/gmail/fce/tmail/gptmail/outlook/mailnest）、`THREADS`、`GROK2API_BASE`、`GROK_PROXY`、`GROK_MAX_ATTEMPTS`。
- 铸币：`uv run python sso_to_cpa.py --all`；补货 `uv run python auto_replenish.py --daemon 600 --min 2`。
- 输出：`keys/grok.txt`（SSO token）、`keys/accounts.txt`（email:密码:sso）。

## 限制
- 许可证 MIT；README 附明确免责声明：仅用于教育/研究，批量注册可能违反平台 ToS 与当地法律，风险自负。
- xAI 主动封锁共享临时邮箱域；维护者生产用 luckmail（Outlook 地址）。
- 不做请求路由/负载均衡，路由交给 grok2api；2026-09-18 起移除代理轮换，仅用单一静态代理。
- 未在本机运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。