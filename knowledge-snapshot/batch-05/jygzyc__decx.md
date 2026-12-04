# jygzyc/decx

- 来源: https://github.com/jygzyc/decx
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jygzyc/decx/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 基于 JADX 反编译器的智能代码分析平台，面向 AI 辅助代码分析。
- 通过 HTTP API、MCP（Model Context Protocol）、独立 CLI 与 workflow skills 提供 Java/Android 代码分析能力。
- 会话管理、代码搜索/源码/交叉引用、APK 分析（manifest、启动 Activity、导出组件、深链、动态广播、AIDL、资源、字符串）、框架分析、设备辅助（system-services、permission-info）。
- JADX GUI 插件：在已打开的 JADX 项目中暴露 HTTP API 与 MCP 工具。
- 附带 AI skills：`decx-cli`、`decx-vulnhunt`（Android 漏洞挖掘）、`decx-poc`（构建 PoC）、`decx-report`（生成报告）。
- 结构化错误码体系（INTERNAL_ERROR、CLASS_NOT_FOUND 等）。

## 用法
- 安装：`npm install -g @jygzyc/decx-cli`，`decx self install`，`decx self skills install --client opencode --client codex`。
- 会话：`decx process open target.apk --name target` → `decx code classes` / `search-global` / `android exported-components` → `decx process close target`。
- 插件：JADX 插件管理器安装 JAR，启用后 HTTP 服务默认 25419，MCP 默认 25420。
- 构建：`cd decx && ./gradlew dist`；`cd decx-cli && npm install && npm run build && npm test`。

## 限制
- 许可证：GNU License（见 LICENSE）。
- 依赖 JADX v1.5.2+（GUI 插件需插件支持）、JDK 17+、Node.js 22.5+。
- 面向 Java/Android 反编译分析，不处理原生二进制。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
