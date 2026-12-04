# autogame-17/prism

- 来源 URL: https://github.com/autogame-17/prism
- 采集方式: web_fetch https://raw.githubusercontent.com/autogame-17/prism/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 桌面本地 LLM 网关（Wails Go+React），把 one-hub 网关封装为进程内 OpenAI 兼容端点，一个 URL 连接 37 家 provider（OpenAI/Anthropic/Gemini/Bedrock/Vertex/DeepSeek/Groq/Zhipu/Moonshot 等）。内置 cloudflared 一键公网 *.trycloudflare.com；桌面 UI 管理渠道/令牌/请求日志/全量 trace；Cursor/Cline/Cherry Studio 配置片段生成器；单二进制、SQLite 默认、可切 MySQL/Postgres；macOS 菜单栏；中英 i18n、明暗主题。
- 用法要点: 从 Releases 下载（macOS dmg / Windows NSIS 或 zip / Linux tar.gz）；五步：Channels→New 填 key（Bedrock 格式 region|AccessKeyID|SecretAccessKey；被墙 provider 填 Outbound proxy）→Tokens→New→Dashboard→Start tunnel→Tokens 页片段图标生成客户端 JSON。源码构建：Go1.24+/Node20+/pnpm9+，`./scripts/fetch_cloudflared.sh` + `wails build`。配置在 ~/Library/Application Support/Prism 等。
- 限制: 未签名发布（macOS 需 xattr 去隔离、Windows SmartScreen）；Linux 需 GTK3 + libwebkit2gtk-4.1；AGPL-3.0；对 one-hub 有 vendored 补丁。
- 验证状态: ok（README 完整抓取）