# 知识卡片：yukkcat/chatgpt2api

- 来源：https://raw.githubusercontent.com/yukkcat/chatgpt2api/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
ChatGPT2API：将 ChatGPT 官网能力接入 OpenAI 兼容 API，提供面向多账号、图片任务与自托管场景的管理控制台。核心：API 网关（Chat Completions、Responses、Messages、搜索、图片生成/编辑、PPT/PSD 文件任务）、对话画图、多账号管理（手动/OAuth/Access Token/Session JSON/CPA/远程 CPA/Sub2API 导入）、凭证与额度、调度与并发、代理出口、日志监控、图片文件存储、提示词库、数据备份、Vue 管理控制台。技术栈 Python 3.13 + Vue 3 + PostgreSQL 18 + Docker。

## 用法要点
- 一键安装：`curl -fsSL https://raw.githubusercontent.com/yukkcat/chatgpt2api/main/deploy/install.sh | sudo bash`（可选 SQLite/本地 PostgreSQL 18 容器/已有 PG URL）。
- Docker Compose：`cp .env.example .env` 设 `CHATGPT2API_AUTH_KEY`，`docker compose up -d`；控制台 `http://localhost:3000`，API `http://localhost:3000/v1`。
- API 用 Bearer Key；接口 `/v1/chat/completions`、`/v1/responses`、`/v1/messages`、`/v1/images/generations` 等。
- 本地开发：后端 `uv sync && uv run main.py`，前端 `web-vue` 下 `npm install && npm run dev`。

## 限制
- 许可证 AGPL-3.0-only（源自 basketikun/chatgpt2api 的 MIT 代码保留原许可）。
- README 警告：通过逆向接入 ChatGPT 官网，非 OpenAI 官方服务，接口可能失效，可能导致账号受限/封禁，勿用重要账号；禁止批量滥用等。
- v3.0 为新起点，不能直接读 2.x 数据，升级需重新配置/导入账号。
- 未在本机部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。