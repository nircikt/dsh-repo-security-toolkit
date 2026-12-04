# doronz88/pymobiledevice3

- 来源: https://github.com/doronz88/pymobiledevice3
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: PyMobileDevice3 —— 纯 Python 3 实现的 iOS 设备交互工具，提供 CLI 与 Python API，跨 Windows/Linux/macOS（类比 adb for iOS）；支持屏幕镜像与控制（触摸/按键/键盘/音频/剪贴板，iOS 27+）、按进程抓包到 Wireshark、strace 式系统调用追踪、JS shell 与 CDP 桥接（Safari/WebView，兼容 Chrome DevTools/VS Code/Playwright）、免 Xcode 开发者服务、syslog/oslog、应用与描述文件、设备文件、崩溃报告、备份、固件更新/恢复与 recovery/DFU。GPL 3.0。
- 用法: `uv tool install --managed-python pymobiledevice3`（或 pipx/pip）；连接后 `pymobiledevice3 usbmux list`、`apps list`、`syslog live`；iOS 17+ 需隧道；完整文档见 doronz88.github.io/pymobiledevice3/。
- 限制: iOS 17+ 需要 no-root 隧道；Windows/Linux 需先装 iTunes 或 usbmuxd 平台前置；GPL v3，闭源商用需先阅读许可 FAQ。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “pure Python 3 implementation for interacting with iOS devices” 与功能列表。
