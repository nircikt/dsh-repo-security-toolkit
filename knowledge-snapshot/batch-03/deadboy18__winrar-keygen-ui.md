# deadboy18/winrar-keygen-ui

## 元数据
- **仓库**: deadboy18/winrar-keygen-ui
- **区间**: batch-03 第 91 个（84–125）
- **来源**: https://raw.githubusercontent.com/deadboy18/winrar-keygen-ui/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT

## 能力
- 纯客户端浏览器版 WinRAR 注册机（Key Generator），演示 WinRAR 许可证验证所用的椭圆曲线密码学（ECDSA）。
- 完全在浏览器内运行，无服务器、无追踪；单文件应用（`index.html`，约 700KB，含 HTML/CSS/JS/资源）。
- 特性：即时生成密钥、实时预览（名字与许可证在 WinRAR About 对话框中的显示效果）、批量模式（多名字一次生成并打包 ZIP 下载）、可分享链接（URL 参数预填 `?name=Alice&license=...`）、会话历史（最近 5 个密钥，仅标签页会话）、深色模式、OS 检测（自动选择 Windows vs macOS/Linux 下载格式）、移动端响应式、加载时实时获取 WinRAR 版本。
- 原理：WinRAR 用基于自定义伽罗瓦域 GF(2¹⁵) 的 ECDSA 验证许可证。私钥对由许可证持有者姓名与许可证类型构成的负载签名，签名按特定格式编码形成 `rarreg.key`，WinRAR 启动时用硬编码公钥验证。私钥与曲线参数由安全研究者逆向获得并公开，本工具纯 JS 实现 GF(2¹⁵) 算术、椭圆曲线点乘与 ECDSA 签名，不捆绑任何 WinRAR 代码。
- 激活方式：下载 `rarkey.rar`（Windows 双击自动导入）；或 `rarreg.key` 拖入 WinRAR 窗口 / 复制到 `%APPDATA%\WinRAR\rarreg.key` 后重启。

## 用法
- 在线：访问 GitHub Pages 演示 `https://deadboy18.github.io/winrar-keygen-ui/`。
- 本地：下载 `index.html`，任意现代浏览器打开，无需依赖与构建。
- 生成后下载 `rarkey.rar`（Windows 最简）或 `rarreg.key`（通用），按 README 步骤导入 WinRAR。

## 限制
- 作者声明：仅供教育与安全研究，演示 ECDSA 在自定义域上的实际应用；明确不纵容软件盗版，鼓励支持正版 WinRAR。
- WinRAR 本身免费可下载，40 天评估期不限制功能，商用建议购买许可证。
- 依赖 bitcookies/winrar-keygen 的逆向研究与开源实现（Credits 列出 @bitcookies、@teknixstuff、@VenimK）。
- 只实现公开文档化的算法，未分发 WinRAR 代码；WinRAR 版本更新可能改变验证细节。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在浏览器中运行验证。
