# daimon3332/outlookregister

- 来源 URL: https://github.com/daimon3332/outlookregister
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/daimon3332/outlookregister/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: Outlook/Hotmail 批量自动注册 + Microsoft Graph OAuth2 `refresh_token` 采集（基于 patchright 浏览器自动化）。能力：并发多代理注册（`concurrent_flows`）、批量成功上限与进程内代理权重重置（`batch_success_limit`）、cookie-first OAuth + 冷启动新浏览器注入 `storage_state` 回退、可选恢复邮箱绑定（接 temp-mail API）、多阶段登录挑战（个人/工作账号选择、保护账号、邮箱验证或口令路径、KMSI、consent、验证码捕获）、按 Ctrl+C 写中断摘要并清理浏览器与 profile、结果追加到 `Results/oauth2.txt`、失败分类与 `log/` 进度日志。配套项目：Easy Proxies（多端口模式必需）、OutlookManage（账号管理）、Outlook OAuth GetToken（单独取 token）。
- 用法要点: 要求 Python 3.10+、可用 HTTP/SOCKS 代理、可选 temp-mail API。`pip install -r requirements.txt` → `patchright install chromium` → 复制 `config.example.json` 为 `config.json`（至少填 `proxy`）→ `python main.py`。`captcha_strategy` 0=全自动 / 1=半自动（人按验证码）/ 2=出现验证码后交人工；`proxy.mode` 为 `single`（`single_port`）或 `multiple`（`port_start`–`port_end`，需 Easy Proxies）；`oauth2` 配 `client_id`/`redirect_url`/`Scopes`。
- 限制: 强依赖可用代理与上游账号体系；启用恢复邮箱绑定需自备 temp-mail API；为 LainsNL/OutlookRegister 的社区 fork，上游可能变动；批量注册账号存在风控/封禁风险；多端口模式强依赖 companion Easy Proxies。
- 验证: README 抓取成功 HTTP 200，含完整 config 字段表、流程图与关键特性说明。
- 验证状态: ok（README 抓取成功，HTTP 200）
