# revanced/revanced-patcher

- 来源: https://github.com/revanced/revanced-patcher
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:49+08:00
- 能力: ReVanced 的安卓 App 补丁库。补丁 Dalvik VM 字节码（反汇编/汇编）、解码并构建 APK 资源、读写任意 APK 内文件、模块化补丁 API。被 ReVanced Manager/CLI/Library 及 revanced-patches 集合使用。
- 用法: Gradle 依赖 `implementation("app.revanced:revanced-patcher:{$version}")`；最小项目模板见 revanced-patches-template；构建按 ReVanced 文档，文档在 repo docs/ 下。
- 限制: GPLv3（修改须同样 GPL 并附构建/安装说明）；面向 Android 应用补丁。
- 验证: HTTP 200，README 含 About/Features/Getting started。