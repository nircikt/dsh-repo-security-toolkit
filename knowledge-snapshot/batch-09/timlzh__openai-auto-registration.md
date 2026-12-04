# timlzh/openai-auto-registration

- 来源: https://github.com/timlzh/openai-auto-registration
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: （半）自动注册 OpenAI 账号并获取 API key 的脚本。流程：sms-active 平台买号接码 → 改 main.py 的 PROXIES 代理与 GMAIL 收信邮箱 → 运行 main.py，按提示买号/填号、邮箱验证、自动完成注册返回 API key。登录步骤用 Selenium + Edge 模拟。
- 用法: 配置 sms-active API key 到环境变量、改 PROXIES/GMAIL、运行 `python main.py`，交互输入 Y/N；需 Edge 驱动与代理。
- 限制: README 顶部声明 2020-12-20 OpenAI 已加 reCAPTCHA，脚本已不可用；sms-active 号码可能收不到码；仅历史/研究价值；需自备代理与 Gmail。
- 验证: raw HEAD 200，README 自述失效。