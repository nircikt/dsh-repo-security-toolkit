# mouseww/anything-analyzer

- 来源: https://github.com/Mouseww/anything-analyzer
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 5. 抓包与流量改写

## 能力
Anything Analyzer —— 全场景抓包 + AI 自动分析。网页（内嵌浏览器 CDP）、桌面应用、终端命令（curl/wget）、脚本（Python/Node）、手机/IoT —— 不管流量从哪来，抓到就汇入同一会话，让 AI 自动逆向分析。三大核心：1) 全场景抓包（内嵌浏览器 CDP Fetch 拦截 + 内置 MITM HTTPS 代理端口 8888，系统代理/手动/Wi-Fi 代理，SSE/WebSocket 识别，存储快照，域名过滤，请求来源标记）；2) AI 智能分析（两阶段：Phase 1 智能过滤噪声、Phase 2 深度分析；5 种分析模式：自动识别/API 逆向/安全审计/性能分析/JS 加密逆向；JS Hook 注入拦截 fetch/XHR/crypto.subtle/CryptoJS/SM2/3/4；加密代码提取；流式输出+多轮追问）；3) MCP 生态集成（MCP Client 接入外部 MCP Server，内置 MCP Server 暴露抓包分析能力给 Claude Desktop/Cursor）。技术栈 Electron 35 + React 19 + TS，内置 MITM（node-forge TLS），CA 证书管理，只读捕获。

## 用法
- 下载 Releases（Windows exe / macOS DMG / Linux AppImage）
- 配置 LLM：Settings → LLM 填 API Key（OpenAI/Anthropic/兼容 API）
- 抓网页：新建 Session → 内嵌浏览器操作 → Start Capture → Analyze
- 抓应用/终端/手机：Settings → MITM 代理 → 安装 CA 证书 → 启用代理 8888 → 配置代理（curl -x、Python proxies、HTTP_PROXY、Wi-Fi 代理）→ 新建 Session → 捕获
- 源码: `pnpm install` → `pnpm dev/test/build`（Node.js ≥18、pnpm）
- 使用说明见 USAGE.md

## 限制
- README 强调不具备非法获取/修改/控制/破坏计算机数据功能，须遵守中国法律。
- 需自配 LLM API；MITM 为只读捕获，单 body 上限 1MB，二进制跳过。
- 属抓包+AI 分析工具，目标须为自有或授权测试环境。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。