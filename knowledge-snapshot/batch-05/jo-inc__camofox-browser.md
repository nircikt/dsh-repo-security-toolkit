# jo-inc/camofox-browser

- 来源: https://github.com/jo-inc/camofox-browser
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jo-inc/camofox-browser/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 面向 AI agent 的反检测浏览器服务，基于 Camoufox（在 C++ 层做指纹伪造的 Firefox fork）。
- C++ 层反检测：绕过 Google、Cloudflare 等多数机器人检测；无 JS shim，伪造在 JS 执行前完成。
- 以 REST API 暴露浏览器能力：无障碍快照（比原始 HTML 小约 90%）、稳定元素 ref（e1/e2）、搜索宏、会话隔离、Cookie 导入、文件上传、代理+GeoIP。
- 支持 YouTube 字幕提取（yt-dlp）、快照截图、大页面分页、下载捕获、DOM 图片提取。
- 提供 OpenClaw/MCP 插件（31 个工具，HTTP 与工具契约一致）、Docker/Fly.io/Railway 部署、VNC 交互登录。
- 结构化日志、会话追踪（Playwright trace）、可选遥测（匿名化，可关闭）。

## 用法
- 安装：`git clone` → `npm install && npm start`，默认端口 9377。
- 或 `npx @askjo/camofox-browser`；OpenClaw 插件 `openclaw plugins install @askjo/camofox-browser`。
- API：`POST /tabs` 创建标签、`GET /tabs/:id/snapshot` 取快照、`POST /tabs/:id/click` 点击、`/youtube/transcript` 字幕。
- 环境变量：`CAMOFOX_API_KEY`（Cookie 导入）、`CAMOFOX_ACCESS_KEY`（全局鉴权）、`PROXY_*` 代理等。

## 限制
- 许可证：MIT。
- 仅支持 Firefox 系 Camoufox 引擎；首次运行需下载约 300MB 浏览器。
- 遥测默认开启（可 `CAMOFOX_CRASH_REPORT_ENABLED=false` 关闭）；Cookie 导入默认关闭需 API key。
- 面向自动化/AI agent，README 含安全模型说明。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
