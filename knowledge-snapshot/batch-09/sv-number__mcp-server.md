# sv-number/mcp-server

- 来源: https://github.com/sv-number/mcp-server
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 手机验证码接码 MCP 服务器（stdio，9 个工具）。让 agent 在指定国家/服务下单私有号码、直接读 SMS 验证码、归还号码。工具：get_balance/list_countries/list_services/order_number/wait_for_code/finish_activation/cancel_activation/request_another_sms/totp_code（RFC6238 本地 TOTP）。覆盖 200+ 国家，含 deliveredPercent 投递率排序。
- 用法: Claude Code `claude mcp add sv-number --env SVN_API_KEY=... -- npx -y sv-number-mcp`；或 JSON 配置 mcpServers；环境变量 SVN_API_KEY（必填）、SVN_API_BASE、SVN_LANG、SVN_POLL_SECONDS；promo SVFREE 首号免费。
- 限制: 仅接码，不发短信/不接打电话，不适用于银行/支付/政府账户；服务为商业付费；key 只在环境变量不落日志；MIT（服务商业）。
- 验证: README 工具表/安装/配置/限制齐全，raw HEAD 200。