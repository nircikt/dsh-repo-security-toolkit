# panxunying/ai-coding-welfare

- 来源: https://github.com/panxunying/ai-coding-welfare
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/panxunying/ai-coding-welfare/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: 「AI Coding 福利站导航」——聚合可白嫖 Claude Code / Codex / Cursor 的免费额度中转站与公益站（DoCode、AgentRouter、AnyRouter、OmniAI、Happy Code、Prime Relay、Matrix、万家灯火、Claude Agent 等 11 个），给出每站首日可得额度、兼容协议、模型、注册链接/邀请码与 Claude Code/Codex/OpenAI SDK 接入配置；由脚本每 6 小时抓取站点公开接口生成 live/history/changelog，含可用性历史、变动日志、Atom 订阅、QQ 群。
- 用法: 选站用邀请链接注册→后台建 API Key→`git clone` 后跑 `bash scripts/quickstart.sh`（或 Windows `scripts/quickstart.ps1`）交互式写 Claude Code 环境变量；本地 `npm test`/`npm run refresh`/`npm run build`；数据在 data/sites.json 等。
- 限制: 仅信息聚合，与各站无隶属、不保证可用性；邀请奖励以各站规则为准；多为付费中转/公益站，可能限速关站；勿丢生产密钥给来源不明中转。
- 验证: 文档/源码分析（仅采集 README，未运行）。