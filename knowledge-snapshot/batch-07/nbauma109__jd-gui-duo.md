# nbauma109/jd-gui-duo

- 来源: https://github.com/nbauma109/jd-gui-duo
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nbauma109/jd-gui-duo/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 2-in-1 Java 反编译器 GUI（基于 JD-CORE v0 模式匹配 + v1 分析算法，并可通过 transformer-api 接入 CFR/Procyon/Fernflower/Vineflower/JADX 等）。支持 APK/DEX/AAR/CLASS/EAR/JAR/JAVA/JMOD/KAR/WAR/ZIP，Open Type/类型层次、大纲树、Maven Central 源码检索、搜索、反编译全部类导出 sources jar、字节码与控制流程图（plantuml）、方法级 patch、jar 对比（JarComp+netbeans diff）、V0 vs V1 对比、构建骨架生成、粘贴日志堆栈跳转、深色模式、会话恢复、单实例。
- 用法: 从 jitpack/GitHub Releases/SourceForge 下载对应平台包，或 `winget install --id Nbauma109.JDGUIDuo`；解压运行。偏好里可选反编译器与 JRE 系统库。
- 限制: 反编译/反编译产物可能不精确（方法 patch 场景）；GPL v3（基于 JD-GUI）；大 APK 需时间。
- 验证: 文档/源码分析（仅采集 README，未运行）。