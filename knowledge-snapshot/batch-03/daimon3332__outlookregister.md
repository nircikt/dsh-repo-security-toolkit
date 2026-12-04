# daimon3332/outlookregister

## 元数据
- **仓库**: daimon3332/outlookregister
- **区间**: batch-03 第 86 个（84–125）
- **来源**: https://raw.githubusercontent.com/daimon3332/outlookregister/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT

## 能力
- Outlook / Hotmail 账号批量自动注册 + Microsoft Graph OAuth2 `refresh_token` 采集，浏览器自动化基于 patchright（反检测版 Playwright）。
- 社区 fork，基于 LainsNL/OutlookRegister，聚焦注册 + OAuth2 加固：恢复邮箱绑定（可选）、多阶段登录挑战、cookie-first OAuth、批量、可中断安全摘要。
- 并发多代理注册（proxy.mode single/multiple 端口范围，max_per_proxy 限次）。
- 批量成功上限：`batch_success_limit` 每批达到后重置进程内代理权重/统计并开始下一批。
- 验证码策略三档：`captcha_strategy` 0 全自动 / 1 半自动（人按验证码）/ 2 出现验证码后移交。
- 可选经 temp-mail/CF Temp Mail API 绑定恢复邮箱（Microsoft "Help us protect your account" 场景），含轮询收码。
- OAuth2：cookie-first，冷启动新浏览器注入 storage_state 回退；处理个人/工作账号选择、保护账号、邮箱证明、KMSI、consent、验证码捕获等中间页。
- 结果追加写入 `Results/oauth2.txt`（格式 `email----{{PASSWORD}}`），日志在 `log/`；Ctrl+C 写中断摘要并清理浏览器/配置。
- 配套项目：Easy Proxies（多端口模式必需）、OutlookManage（账号管理）、Outlook OAuth GetToken（单独取 token）。

## 用法
```bash
git clone <this-repo-url>
cd OutlookRegister
pip install -r requirements.txt
patchright install chromium
cp config.example.json config.json   # Windows: copy
python main.py
```
关键配置（config.json）：`email_suffix`、`headless`、`captcha_strategy`、`concurrent_flows`、`tasks`、`success_tasks`、`proxy`（host/type/port）、`oauth2`（enable_oauth2、client_id、redirect_url、Scopes）、`temp_mail`（enabled/base_url/admin_{{PASSWORD}}/domain 等）。

## 限制
- 需要可用的 HTTP/SOCKS 代理（强烈建议）；多端口模式必须先启动配套 Easy Proxies。
- 需要 Python 3.10+；验证码全自动模式对按持式（press-and-hold）验证码的成功率依赖配置与重试次数。
- 需要合法的 Microsoft 公共 client_id 与已注册 redirect_url；OAuth 授权依赖微软账号流程变化。
- 仅供学习研究用途，README 未明示许可证之外的限制声明但属自动化注册类工具，使用需遵守目标平台条款。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
