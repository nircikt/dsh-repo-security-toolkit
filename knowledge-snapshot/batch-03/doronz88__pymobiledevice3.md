# doronz88/pymobiledevice3

## 元数据
- **仓库**: doronz88/pymobiledevice3
- **区间**: batch-03 第 101 个（84–125）
- **来源**: https://raw.githubusercontent.com/doronz88/pymobiledevice3/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: GPL-3.0

## 能力
- PyMobileDevice3：纯 Python 3 的 iOS 设备交互实现（iPhone/iPad），同时提供命令行工具与 Python API，跨 Windows/Linux/macOS；"iOS 世界的 adb"。
- 亮点：
  - 屏幕镜像与控制：浏览器或 VNC 客户端中带触摸、按钮、键盘、音频、剪贴板（iOS 27+）。
  - 按进程抓包：直接抓进 Wireshark。
  - strace 风格系统调用跟踪：所有进程实时跟踪（kdebug）。
  - JavaScript shell 与 CDP 桥：Safari 与 WebView（Chrome DevTools、VS Code、Playwright）。
  - 无 Xcode 的开发者服务：截图、位置模拟、sysmon、DDI 挂载；iOS 17+ 经免 root tunnel 自动构建（Windows/Linux 亦可）。
  - Syslog/oslog、应用与描述文件、设备文件、崩溃报告、备份、固件更新/恢复与 recovery/DFU。
- 安装：推荐 uv（自动配 Python 并放 PATH）；`uv tool install --managed-python pymobiledevice3`、`uv tool upgrade`、`uvx --managed-python pymobiledevice3 usbmux list`、`pipx install`、或项目虚拟环境 `pip install pymobiledevice3`。PyPI 是唯一官方渠道。
- 平台前置：Windows/Linux 需安装 iTunes 或 usbmuxd；连设备后 `pymobiledevice3 usbmux list`、`apps list`（首次需在设备上点 Trust）、`syslog live`。
- 文档：https://doronz88.github.io/pymobiledevice3/（安装、CLI recipes、iOS17+ tunnels、Python API、协议内部）。
- Claude Code 插件：设备操作 agent skill，`/plugin marketplace add doronz88/pymobiledevice3` 安装。

## 用法
```shell
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows PowerShell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv tool install --managed-python pymobiledevice3

pymobiledevice3 usbmux list
pymobiledevice3 apps list
pymobiledevice3 syslog live
```

## 限制
- GPL-3.0：闭源商用需先阅读 FAQ 评估义务。
- iOS 17+ 需要 tunnel（免 root，但依赖系统与网络环境）；不同 iOS 版本功能矩阵有差异。
- Windows/Linux 需 iTunes/usbmuxd 前置；部分高级功能（DDI、屏幕控制）受设备与系统版本限制。
- PyPI 为唯一官方渠道，第三方打包（如 AUR python-pymobiledevice3）不受支持、可能过时。
- 仅面向自有或授权设备；GPL 许可需注意分发义务。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或连接设备实测。
