# asasugar/aiaccountpoolx

- 来源 URL: https://github.com/asasugar/aiaccountpoolx
- 采集方式: web_fetch https://raw.githubusercontent.com/asasugar/aiaccountpoolx/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: OpenAI 账号注册与 Token 管理系统（FastAPI 后端 + Vue3 控制台 + SQLite）。HTTP/OAuth 注册、单次/批量循环、并发控制；邮箱支持 IMAP/Tempmail.lol/QQ/Outlook（OAuth2 IMAP），IMAP 自动生成别名并轮询验证码；Token/账号管理（列表/搜索/导出/删除/刷新/占用释放/统计）；Vue3 三栏面板 + WebSocket 实时日志；NewAPI 渠道同步（测试/更新/删除/一键同步）；代理池（静态/动态 API，轮询/随机/最少使用）+ 可选 AWS API Gateway 多区域出口轮换。平台注册表模式扩展。
- 用法要点: 环境 Node18+/pnpm8+/Python3.10+；`pnpm install:all`；复制 packages/backend/config.example.json 为 config.json 并填 imap/proxy/newapi/aws/outlook 等；`pnpm dev`（前端 3000/后端 1455）；Docker `docker compose up -d --build`；API /api/platforms、/api/task/*、/api/tokens、/api/accounts、/api/newapi/*、WS /api/ws/logs。
- 限制: 不提交真实凭证；需自备邮箱/代理/AWS/NewAPI；仅供学习研究测试，需遵守平台条款与法规；手动改 config.json 需重启生效。
- 验证状态: ok（README 完整抓取）