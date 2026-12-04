# 知识卡片：BerriAI/litellm

- 来源：https://raw.githubusercontent.com/BerriAI/litellm/main/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:40:00+08:00

## 能力
开源 AI 网关，统一接口调用 100+ LLM（OpenAI/Anthropic/Gemini/Bedrock/Azure 等），OpenAI 格式兼容。可作 Python SDK 或集中式 Proxy Server。支持虚拟 key、花费追踪、护栏、负载均衡、管理面板、自动路由（Auto Router）、A2A 协议、MCP 工具网关、Agent Harness（Claude Code/Codex/OpenCode/pi/Deep Agents）。

## 用法要点
- Python SDK：`uv add litellm`；`from litellm import completion`。
- Proxy：`uv tool install 'litellm[proxy]'`；`litellm --model gpt-6.1-sol`；客户端 base_url `http://0.0.0.0:4000`。
- 生产部署：AWS ECS Fargate+Terraform、GCP Cloud Run+Terraform、Docker `-stable` 标签、Helm chart。
- 开发：`make bootstrap`；后端 `uv run python litellm/proxy/proxy_cli.py`；前端 `cd litellm/ui/litellm-dashboard && npm run dev`。
- 镜像签名：cosign verify（keyless，证书身份为 project-releaser workflow）。

## 限制
- 企业版功能（SSO、专业支持、自定义 SLA 等）需商业许可。
- 代码质量遵循 Google Python Style Guide，Ruff+basedpyright+循环导入检测+导入安全检查必须通过。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。