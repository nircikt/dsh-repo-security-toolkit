# 知识卡片：x-dr/chatgptproxyapi

- 来源：https://raw.githubusercontent.com/x-dr/chatgptproxyapi/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:48:00+08:00

## 能力
ChatGPTProxyAPI：利用 Cloudflare Worker / Pages 中转 `api.openai.com` 的 API 代理，把官方接口替换为自建域名访问。支持 Worker 中转、Pages 中转（含余额查询）、Docker 部署。提供演示站与多语言客户端示例（JS fetch、Python requests、node chatgpt 库），支持查询订阅/余额（`/v1/dashboard/billing/subscription`、`/usage`）。

## 用法要点
- Worker：新建 Cloudflare Worker，粘贴 `cf_worker.js` 部署，绑定未被墙域名，用该域名替代 `api.openai.com`。
- Pages：用 Use this template 建库 → Cloudflare Pages Connect to Git → 默认构建部署 → 把官方接口替换为 `xxx.pages.dev`。
- Docker（需境外 VPS，作者提示不支持 sse 不建议）：`docker run -itd --name openaiproxy -p 3000:3000 --restart=always gindex/openaiproxy:latest`，调用 `http://vpsip:3000/proxy/v1/chat/completions`。
- 客户端：`Authorization: Bearer sk-xxx`，接口与 OpenAI 兼容。

## 限制
- README 未列明确开源许可证（以仓库 LICENSE 为准）。
- Docker 方案不支持 SSE；演示站为公共服务，大规模使用需自行部署。
- 中转涉及第三方服务合规，仅用于本人授权环境。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。