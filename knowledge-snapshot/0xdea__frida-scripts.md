# 知识卡片：0xdea/frida-scripts

- 来源：https://api.github.com/repos/0xdea/frida-scripts/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T08:00:00+08:00

## 能力
Frida 插桩脚本集合，简化移动 App 逆向。含 iOS/Android/Linux 三平台脚本：ObjC/Java/Module 追踪器、类与方法枚举器、杂项脚本集。测试于 Frida 17.3.2。

## 用法要点
- iOS：`r2frida_ios_trace.js`（全功能 ObjC/Module 追踪）、`r2frida_ios_enum.js`（枚举 ObjC 类与方法）、`ios-snippets/`。
- Android：`r2frida_android_trace.js`（Java/Module 追踪）、`r2frida_android_enum.js`（枚举 Java 类与方法）、`android-snippets/`。
- Linux：`r2frida_linux_trace.js`（函数调用追踪）、`r2frida_linux_enum.js`（枚举模块与函数）。
- 加载方式：用 `frida -U -l <script> -f <package>` 或 `frida-trace`；配合 r2frida 插件在 radare2 中 `r2 frida://0` 后 `. <script>`。
- 参考：Brida（https://github.com/federicodotta/Brida）已集成部分脚本。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE）。
- iOS/Android 部分脚本需 Frida <17.0.0 的 API，17.x 可能需调整。
- 仅提供脚本，实际效果取决于目标 App 加固与反调试。

## 验证
- README 原文已落盘（本文件）。
- 未在本机运行（shell 不可用）。