# folkbench/folkbench

- 来源: https://github.com/folkbench/folkbench
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/folkbench/folkbench/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: AI 中转站评测与降智监控平台。聚合 AI API 中转站公开目录与榜单快照，按模型比较可用率、稳定性、响应速度、成本；提供模型身份探针（降智监控）、中转站对比；配套开源桌面客户端 Folkbench Switch（Tauri+Rust）在 Claude Code/Codex/Gemini CLI/Aider/OpenCode/Kimi CLI/DeepSeek Harness 等工具间切换中转站配置。
- 用法:
  - 网站: folkbench.com 查看 rankings/arena/stations
  - 客户端: 从 Releases 下载 Switch（macOS .dmg / Windows .exe），保存服务商 Base URL 与 API Key，预览差异后应用到目标工具
  - 支持工具配置路径: Claude Code `~/.claude/settings.json`、Codex `~/.codex/config.toml`、Gemini CLI `~/.gemini/.env` 等
- 限制: 客户端 `apps/switch/` 为 Apache-2.0，博客/图片/品牌素材许可另见 LICENSE.md；公开快照不含原始运行记录、不承诺可复算；排序含合作档位与运营加权；联网功能需网络。
- 验证: README 结构完整（榜单快照、功能入口、Switch 说明、支持工具表、社区、引用徽章），内容自洽。
- 验证状态: 文档/源码分析