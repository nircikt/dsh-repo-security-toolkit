# ibotpeaches/apktool

- 来源: https://github.com/ibotpeaches/apktool
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/ibotpeaches/apktool/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Android APK 逆向工程核心工具：将第三方闭源二进制 Android 应用的资源解码到近乎原始形态，并可在修改后重建。
- 支持 smali 代码逐步调试，提供项目式文件结构，自动化重复任务（如构建 APK）。
- 分支：`main` 为 Apktool 3.x，`2.x` 为 2.x 维护分支。
- 提供项目页、文档、构建指南、下载镜像、变更日志等配套资源。

## 用法
- 解码：`apktool d app.apk`；重建：`apktool b`（结合项目式结构）。
- 安装与构建见 https://apktool.org/docs/build。
- 文档：https://apktool.org/wiki/the-basics/intro。

## 限制
- README 明确声明 **NOT** 用于盗版及其他非合法用途，面向本地化、加功能、自定义平台支持等合法目的。
- 许可证：Apache 2.0。
- 需要 JDK 环境，复杂资源/混淆 APK 可能解码不完整。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
