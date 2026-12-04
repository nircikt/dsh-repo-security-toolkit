# ch0pin/medusa

- 来源 URL: https://github.com/ch0pin/medusa
- 采集方式: web_fetch https://raw.githubusercontent.com/ch0pin/medusa/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 模块化运行时测试/分析框架（FRIDA 底层，100+ 模块），面向 Android/iOS 渗透与恶意软件分析；SSL pinning 绕过、网络/WebView 监控、API 调用追踪、内存/加密检查、恶意行为监控；含 medusa（动态）与 mango（静态准备：manifest 解析、攻击面枚举、APK patch/gadget 注入）两模块；可选 MCP server。
- 用法要点: Linux/macOS（Windows 功能受限）+ Python3.12+ + Node/npm + adb + Frida 设备 + frida-server；venv `pip install -r requirements.txt`（MCP 用 requirements-mcp.txt）+ `npm ci` + `npm run build:bridges`；`/path/to/medusa/medusa` 启动，`help/show all/info/use/run -f <pkg>/loaddevice`；mango `python3 mango.py <db>`，`pull/import/patch/patch gadget/show exposure`；MCP `MEDUSA_MCP_TRANSPORT=streamable-http python medusa_android_mcp.py`。
- 限制: 需越狱/root 设备与 frida-server；Windows 功能受限；bridge 需按 Frida17 重建；部分能力随设备/系统版本差异。
- 验证状态: ok（README 抓取成功，HTTP 200）