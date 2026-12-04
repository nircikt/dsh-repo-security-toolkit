# suyxh/chatgpt-web-sea

- 来源: https://github.com/suyxh/chatgpt-web-sea
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 基于 chatgpt-web 二开的 ChatGPT 风格 Web 前端（Node + Vite + pnpm）。支持所有 OpenAI 兼容模型；兼容 Kimi/阶跃/通义/智谱/秘塔/聆心/星火等免费 API 及 OneAPI/New API 中转；模型自由配置页、图片上传（七牛云）、conversation_id、内置中文调教提示词。
- 用法: 后端 `cd service && pnpm install && pnpm start`；前端根目录 `pnpm bootstrap && pnpm dev`；Docker `jarvis0426/chatgpt-web-sea:latest`（-p 3002，配 Qiniuyun_* 与 DEBUG）；前端改 .env 的 VITE_GLOB_API_URL；模型配置页填 API Key/代理地址/模型列表。
- 限制: MIT；须守法，禁止未备案对公众提供生成式服务；图片上传依赖七牛云；语音/用户/订单/支付/后台未实现；Node ^16||^18||^19。
- 验证: README 介绍/安装/环境变量/打包/FAQ 齐全，raw HEAD 200。