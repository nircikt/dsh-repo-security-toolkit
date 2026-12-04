# 知识卡片：songquanpeng/one-api

- 来源：https://raw.githubusercontent.com/songquanpeng/one-api/main/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:40:00+08:00

## 能力
通过标准 OpenAI API 格式访问所有大模型，开箱即用。支持 OpenAI/Azure/Claude/Gemini/Mistral/豆包/文心/通义/星火/ChatGLM/混元/Moonshot/百川/MINIMAX/Groq/Ollama/零一/阶跃/Coze/Cohere/DeepSeek/Cloudflare Workers AI/DeepL/together.ai/novita/硅基流动/xAI 等。

## 用法要点
- Docker 部署：`docker run --name one-api -d --restart always -p 3000:3000 -e TZ=Asia/Shanghai -v /data/one-api:/data justsong/one-api`。
- 初始账号 root/123456，登录后必须改密码。
- 多机部署：统一 SESSION_SECRET、SQL_DSN（MySQL）、NODE_TYPE=slave、SYNC_FREQUENCY、REDIS_CONN_STRING。
- 渠道管理、令牌管理、兑换码、用户分组、模型映射、失败重试、绘图接口、Turnstile 校验。
- 环境变量：REDIS_CONN_STRING、SESSION_SECRET、SQL_DSN、LOG_SQL_DSN、FRONTEND_BASE_URL、MEMORY_CACHE_ENABLED、SYNC_FREQUENCY、NODE_TYPE、CHANNEL_UPDATE_FREQUENCY、CHANNEL_TEST_FREQUENCY、POLLING_INTERVAL、BATCH_UPDATE_ENABLED、GLOBAL_API_RATE_LIMIT、GLOBAL_WEB_RATE_LIMIT、TIKTOKEN_CACHE_DIR、RELAY_TIMEOUT、RELAY_PROXY、THEME 等。

## 限制
- 许可证 MIT，但必须保留页面底部署名及指向本项目的链接；二开同样适用。
- 使用须遵守 OpenAI 使用条款及法律法规；中国地区不得对公众提供未备案的生成式 AI 服务。
- 额度计算：分组倍率 × 模型倍率 ×（提示 token + 补全 token × 补全倍率）。

## 验证
- README 原文已落盘（本文件）。
- 未在本机部署（shell 不可用）。