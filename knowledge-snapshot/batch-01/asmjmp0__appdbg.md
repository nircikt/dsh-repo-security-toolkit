# asmjmp0/appdbg

- 来源 URL: https://github.com/asmjmp0/appdbg
- 采集方式: web_fetch https://raw.githubusercontent.com/asmjmp0/appdbg/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 在原生 JVM 中运行 Android dex 文件。类加载前修改每个类、加载后修改类每一项、Hook Java 方法、自行或借 unidbg 实现 native 方法、基于 fernflower 的伪源码行级调试能力。基于 patch-jvm 免自行 patch JVM。
- 用法要点: IDEA 打开项目；运行 core/src/test/java/suites 测试；settings.gradle include ':test-app' 构建测试 App；`./gradlew publishToMavenLocal` 后 `implementation "jmp0.appdbg:core:1.0-SNAPSHOT"`；unidbg 实现 native（appdbg 自动生成反射方法）；源码行级调试：实现 IApkConfig 设 generateJarFile/jarWithDebugInfo=true 生成 jar→同步 gradle→选 temp/**/decompile_source 源文件→forceDecompile=false 设断点→debug 运行。问题看 PatchJDK.md。
- 限制: 作者难完整实现 Android runtime；需 IDEA + patch-jvm；仍在完善。
- 验证状态: ok（README 完整抓取）