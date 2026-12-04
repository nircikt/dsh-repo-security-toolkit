# nowsecure/r2frida

- 来源: https://github.com/nowsecure/r2frida
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nowsecure/r2frida/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: radare2 的自包含插件，内置 frida，用 r2 命令（不限于 Frida 脚本）插桩本地/远程进程。可运行未修改的 Frida 脚本（`:.`）、执行 C/JS/TS 片段、attach/spawn/launch、列 sections/symbols/exports/classes/methods、内存搜索与读写、替换方法实现/挂钩、支持 Dalvik/Java/ObjC/Swift/C、信号与断点、fs/debug 后端、r2pipe 自动化；跨 x64/arm32/arm64 的 Linux/Windows/macOS/iOS/Android。
- 用法: `r2pm -ci r2frida` 安装；`r2 frida://0` 连接本地；`r2 frida://attach/usb//<pid>`、`frida://spawn/usb//AppName`；命令 `:i` 信息、`:dm` maps、`:dt fread` 跟踪、`:dk` 信号；`R2FRIDA_SAFE_IO` 等环境变量调行为。
- 限制: 需匹配 radare2 版本（CI 测 6.2.2）；Termux 需先设 LD_LIBRARY_PATH；动态插桩需目标可调试环境。
- 验证: 文档/源码分析（仅采集 README，未编译）。