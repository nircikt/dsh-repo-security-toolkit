# symgraph/idassist

- 来源: https://github.com/symgraph/idassist
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: IDA Pro 的 LLM 驱动逆向插件（Python + PySide6，IDA 9.0+ 可停靠面板）。函数自然语言解释+安全分析、交互式查询聊天（#func/#addr/#line/#range 宏）、AI 重命名建议、语义知识图谱（调用/数据流/安全特征+可视化+社区检测）、RAG 文档检索（Whoosh 文本+向量）、SymGraph 协作、ReAct 自主 agent、扩展思考分级、MCP 集成、函数调用、RLHF 反馈。多 provider：Anthropic/OpenAI/OAuth/CLI/Bedrock/Ollama/LiteLLM。
- 用法: `hcli plugin install idassist` 或解压 release 到 IDA plugins 目录并用 IDA 自带 python 装 requirements.txt；启动 IDA 打开二进制按 Ctrl+Shift+A；Settings 配 provider；Explain 标签解释函数；Semantic Graph 重建索引/语义/安全/网络流/社区检测。
- 限制: 需 IDA Pro 9.0+ 与 PySide6，Hex-Rays 推荐；模型 ID 需按端点填；本地 SQLite 持久化；见 LICENSE。
- 验证: README 功能/架构/安装/provider/图谱/快捷键齐全，raw HEAD 200。