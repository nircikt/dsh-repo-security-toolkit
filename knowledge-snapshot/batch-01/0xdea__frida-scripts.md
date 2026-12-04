# 0xdea/frida-scripts

- 来源 URL: https://github.com/0xdea/frida-scripts
- 采集方式: web_fetch https://raw.githubusercontent.com/0xdea/frida-scripts/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 一组 Frida.re 动态插桩脚本集合，用于移动 App 逆向。iOS：raptor_frida_ios_trace.js（ObjC/Module 全功能追踪）、raptor_frida_ios_enum.js（枚举 ObjC 类/方法）、ios-snippets。Android：raptor_frida_android_trace.js（Java/Module 追踪）、raptor_frida_android_enum.js（枚举 Java 类/方法）、android-snippets。Linux：raptor_frida_linux_trace.js、raptor_frida_linux_enum.js。
- 用法要点: 用 frida 加载对应脚本，如 `frida -U -f <package> -l raptor_frida_android_trace.js`；iOS/Android 脚本可能需按目标微调；参考 Brida 项目获取维护版；兼容 Frida 17.3.2（snippets 在 17.0.0 前测试）。
- 限制: 仅覆盖 iOS/Android/Linux（无 Windows/macOS 脚本，TODO 中）；脚本可能需 tweak；非开箱即用的全平台方案。
- 验证状态: ok（README 完整抓取）