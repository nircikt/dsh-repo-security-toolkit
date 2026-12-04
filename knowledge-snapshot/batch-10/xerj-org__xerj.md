# 知识卡片：xerj-org/xerj

- 来源：https://raw.githubusercontent.com/xerj-org/xerj/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
XERJ：单个 Rust 二进制的 AI 原生搜索引擎，本地优先，提供 BM25 全文、向量（kNN）与混合检索，代码搜索（tree-sitter AST 感知）、Agent 长期记忆（`/_memory/{namespace}`），并暴露 Elasticsearch 兼容 API。XERJ Query-1（rc.101 起，仅发布二进制）把问题转成小程序在已存事实上运行，离线、无 embedding、无 GPU，返回引用事实、UNKNOWN/CONFLICT。可作为 Elasticsearch 替代、代码库 Q&A/RAG、安全审计、日志分析、Agent 记忆。

## 用法要点
- 安装：`curl -fsSL https://xerj.org/get | sh`（Windows PowerShell `irm https://xerj.org/get.ps1 | iex`；Nix `nix run github:xerj-org/xerj -- --version`）。单静态二进制，无 JVM。
- 启动：`xerj --insecure --data-dir ~/xerj-data &`，等 `http://localhost:9200` 响应。
- 索引：`xerj autoindex ~/my-project`；搜索 `xerj search "..."`；定义跳转 `xerj def "symbol"`。
- 接入 Agent：`xerj init` 一键接入 Claude Code/Cursor（MCP + skill）；MCP 工具 `xerj_search`/`xerj_def`/`xerj_memory_store` 等，也可 `xerj mcp --http` 走 MCP Streamable HTTP。
- 源码构建：`cd engine && cargo build --release -p xerj-server`。

## 限制
- 引擎源码 Apache-2.0；XERJ Query-1 模型 crate 为专有，仅随发布二进制分发，源码构建不含 `/_facts` 路由与 `xerj_facts_ask` 工具。
- `--insecure` 关闭 TLS 与 API-key 鉴权，所有能访问端口的调用者等同超级用户，仅限单人开发机（默认绑 127.0.0.1）。
- 未在本机安装/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200（正文超长，含安装/检索/MCP 客户端表）。
- 未在本机运行（shell 不可用）。