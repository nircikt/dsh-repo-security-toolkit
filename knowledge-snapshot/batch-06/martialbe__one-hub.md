# martialbe/one-hub

- 来源: https://github.com/MartialBE/one-hub
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
基于 one-api 二次开发的 LLM API 中转/分发平台。全新 UI、用户仪表盘、管理员分析统计、重构供应商模块、Azure Speech 模拟 TTS、渠道独立 http/socks5 代理、动态用户模型列表、自定义测速模型、日志请求耗时、非 OpenAI 模型函数调用、完成倍率自定义、分页排序、Telegram bot、模型按次收费、模型通配符、配置文件启动、模型价格更新、自动获取供应商模型、仅聊天模式、支付、用户组 RPM、Prometheus 监控、Uptime Kuma 状态监控、用户分组自动升级、月度账单、多策略价格更新、Gemini/Claude 格式 API、Webauthn 登录。供应商覆盖 OpenAI/Azure/Anthropic/Gemini/百度文心/通义千问/讯飞星火/智谱/腾讯混元/百川/MiniMax/Deepseek/Moonshot/Mistral/Groq/Amazon Bedrock/零一万物/Cloudflare AI/Midjourney/Cohere/Stability AI/Coze/Ollama/Suno 等。

## 用法
- 演示 https://one-hub.xiao5.info/ ，文档 https://one-hub-doc.vercel.app/
- Docker 镜像 ghcr.io / dockerHub `martialbe/one-api`
- 缺新模型在「后台-模型价格-更新价格」更新
- 支持配置文件启动、环境变量开启监控/账单等

## 限制
- **数据库与原版 one-api 不兼容，禁止与原版混用**。
- 个人学习使用，不保证稳定性、不提供技术支持；须遵守 OpenAI 条款与法律法规，不得非法用途；勿对中国地区公众提供未备案生成式 AI 服务。
- 除新增供应商外，程序自带模型列表不再常规更新。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未部署/运行。