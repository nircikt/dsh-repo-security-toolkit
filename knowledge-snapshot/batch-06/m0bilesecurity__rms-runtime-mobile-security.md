# m0bilesecurity/rms-runtime-mobile-security

- 来源: https://github.com/m0bilesecurity/RMS-Runtime-Mobile-Security
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 3. 动态插桩与 Hook

## 能力
基于 FRIDA 的 Web 界面（npm 包 rms-runtime-mobile-security），在运行时操控 Android 与 iOS App。功能：dump 全部已加载类与方法、即时 hook、追踪方法参数与返回值、加载自定义脚本、堆上搜索类实例并调用方法、自动生成全方法 hook 模板、检测新加载类、API Monitor（Android，20 类，可扩展）、监控 native 函数（libc open/close/read/write/unlink/remove）、注入 Stetho、File Manager（Beta）、iOS 静态分析。默认端口 5491。

## 用法
1. 装 NodeJS + FRIDA CLI，目标设备运行 frida-server（`frida-ps -U` 冒烟测试）
2. `npm install -g rms-runtime-mobile-security`
3. `rms`（或 `RMS-Runtime-Mobile-Security`），可 `--port 9000`
4. 浏览器开 http://127.0.0.1:5491/
- 开发模式: `git clone` → `npm install` → `node rms.js`；改 agent 后 `npm run compile`

## 限制
- 仅单设备；Safari socket 不可用，需 Chrome。
- 复杂方法可能加载失败；代码未优化。
- 仅 macOS 主测，Win/Linux 可能需微调。
- 仅用于授权 App 安全测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL v3。