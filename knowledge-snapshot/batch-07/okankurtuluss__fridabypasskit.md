# okankurtuluss/fridabypasskit

- 来源: https://github.com/okankurtuluss/fridabypasskit
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/okankurtuluss/fridabypasskit/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:50+08:00
- 能力: 一个 Frida 脚本，绕过 Android 常见安全检测：Root 检测（隐藏 su/Magisk/root 管理类，Hook File.exists/Runtime.exec/PackageManager/系统属性）、SSL Pinning（Hook TrustManagerImpl.verifyChain/checkTrustedRecursive，OkHttp/Retrofit/自定义）、模拟器检测（伪造 telephony/build 属性）、调试检测（Hook Debug.isDebuggerConnected）。
- 用法: 需 root 安卓机/模拟器 + frida-server；`pip install frida-tools`；按架构下载 frida-server 推送 `/data/local/tmp/` 并 root 运行；`frida -U -f com.example.app -l FridaBypassKit.js` spawn 挂钩。
- 限制: 仅供教育/研究，需 root 环境；对额外 pinning 插件可能需自行补充；作者不担责。
- 验证: 文档/源码分析（仅采集 README，未运行）。