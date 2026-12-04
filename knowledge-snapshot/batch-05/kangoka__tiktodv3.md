# kangoka/tiktodv3

- 来源: https://github.com/kangoka/tiktodv3
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kangoka/tiktodv3/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Windows 桌面工具，通过 Zefoy 第三方服务协调对指定 TikTok 视频 URL 的互动。
- 使用 CustomTkinter 做 UI、CloakBrowser/Playwright 做浏览器控制、Tesseract OCR 识别验证码文本。
- 明确的状态机：IDLE → SETTING_UP → READY → RUNNING → STOPPING。
- 自动发现可用模式、内存中 OCR（不落盘）、稳定图像验证码就绪检查、确认发送计数、进度/百分比/耗时展示、有界重试退避、限速暂停。
- 亮/暗主题、键盘可达、日志只读可复制、依赖预检。

## 用法
- 环境：Windows 10+、Python 3.10+、Tesseract OCR（在 PATH）、联网。
- 源码安装：`git clone` → `python -m venv .venv` → 激活 → `pip install -r requirements-lock.txt` → `python -m tiktodv3`。
- 工作流：接受授权声明 → 输入 TikTok URL 与目标量 → Setup（检查 Tesseract、启动 CloakBrowser、解验证码、发现模式）→ 选模式 Start → Stop/Escape。
- 快捷键：Alt+S、Alt+M、Alt+T、Ctrl+Tab、Ctrl+L、Ctrl+G、Escape。
- 构建：`.\scripts\build.ps1` 产出 `dist/tiktodv3.exe`。
- 离线验证：`python -m verification.core`、`python -m verification.gui`、`ruff check .`、`mypy .`。

## 限制
- 许可证：Apache License 2.0。
- 依赖第三方 Zefoy 服务与 TikTok/Zefoy 规则，README 声明可能违规、需授权，存在账号限制/隐私/法律风险。
- CloakBrowser 首次使用下载约 200MB；Tesseract 为外部系统依赖。
- 不做在线验证，实时兼容性需授权操作者手动验证。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
