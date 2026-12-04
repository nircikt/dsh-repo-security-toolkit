# secfathy/otpkit

- 来源: https://github.com/secfathy/otpkit
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:51+08:00
- 能力: MCP 服务器，创建一次性邮箱/免费手机号、查收件箱、自动从消息中提取 OTP 验证码与验证链接。零 API key（grabmail/catchmail/guerrillamail/maildrop 邮箱 + receive-sms-free 免费短信；可选 5sim/smspool 付费私有号）。11 个工具（create_temp_email/check_email/wait_for_email/list_temp_emails/list_free_sms_numbers/read_free_sms/wait_for_sms/buy_temp_number/check_paid_sms/extract_otp_from_text 等），OTP 正则 4–8 位、链接按 verify/confirm/activate 等关键词排序。
- 用法: `uvx otpkit` 或 `pip install git+...`；Claude Code `claude mcp add otpkit -- uvx otpkit`；各 MCP 客户端 JSON 配置 `{"command":"uvx","args":["otpkit"]}`；付费短信设 `FIVESIM_API_KEY`/`SMSPOOL_API_KEY`。
- 限制: MIT；Python 3.10+、依赖 mcp 与 httpx；免费短信为公开共享号，勿用于真实/敏感账户；grabmail 地址无过期、guerrillamail 约 1 小时过期、maildrop 为公共收件箱。
- 验证: HTTP 200，README 含工具表、架构图与多客户端配置。