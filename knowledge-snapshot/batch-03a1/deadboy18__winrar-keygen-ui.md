# deadboy18/winrar-keygen-ui

- 来源 URL: https://github.com/deadboy18/winrar-keygen-ui
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/deadboy18/winrar-keygen-ui/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: 纯客户端浏览器版 WinRAR 许可证密钥生成器，演示 WinRAR 授权校验所用的自定义 GF(2¹⁵) 域上椭圆曲线数字签名（ECDSA）机制。功能：即时生成（100% 浏览器内、无服务器无追踪）、实时预览（显示名称与许可证在 WinRAR About 对话框中的外观）、批量模式（多名称一次生成并打包 ZIP 下载）、可分享链接（URL 参数 `?name=...&license=...` 预填）、会话历史（最近 5 个密钥可复制/重下）、暗色模式、OS 检测（按 Windows/macOS/Linux 选下载格式）、实时版本检查（从 win-rar.com 取当前版本）。整个应用自包含于单个 `index.html`（约 700KB，含 HTML/CSS/JS/内嵌资源）。
- 用法要点: 推荐用 GitHub Pages 在线 demo `https://deadboy18.github.io/winrar-keygen-ui/`；或下载 `index.html` 用现代浏览器直接打开（无依赖、无构建步骤）。激活：生成并下载 `rarkey.rar`（Windows 双击自动导入），或用 `rarreg.key` 拖入 WinRAR 窗口 / 复制到 `%APPDATA%\WinRAR\rarreg.key` 后重启 WinRAR。
- 限制: 仅前端演示，纯 JS 独立实现数学，未捆绑任何 WinRAR 代码；依赖上游逆向研究（bitcookies/winrar-keygen 等）公开的私钥与曲线参数；作者声明仅用于教育与安全研究、反对软件盗版，WinRAR 本身免费且 40 天评估期不限制功能；许可 MIT。
- 验证: README 抓取成功 HTTP 200，含原理、功能表、用法、项目结构与致谢，自洽。
- 验证状态: ok（README 抓取成功，HTTP 200）
