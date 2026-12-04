# piasy/fridaandroidtracer

- 来源: https://github.com/piasy/FridaAndroidTracer
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/piasy/fridaandroidtracer/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: 一个可运行 jar，根据要 hook 的 Android 类生成 Frida JavaScript hook 脚本（自动为类的方法生成 hook 模板），加速逆向时写 frida hook。
- 用法: 取仓库内预构建 shadow jar（FridaAndroidTracer.jar）或用 IntelliJ 打开源码；`java -jar FridaAndroidTracer.jar -c <classes> [-j <jars>] [-o <output>] [-p] [-a] [-s <skip>]`；-p 含私有方法、-a 展开数组值、-s 跳过方法。
- 限制: 仅生成脚本，需配合 frida 运行；参数有限；仅供授权分析。
- 验证: 文档/源码分析（仅采集 README，未运行）。