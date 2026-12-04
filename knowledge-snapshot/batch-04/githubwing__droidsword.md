# githubwing/droidsword

- 来源: https://github.com/githubwing/droidsword
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/githubwing/droidsword/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:21+08:00
- 能力: Xposed 模块（逆向辅助），快速定位 Android UI 信息：top Activity、top Fragment、top Dialog、View 点击监听器信息。功能含“灰色按钮克星”（绕过置灰禁用按钮）、“文字修改神器”（改界面文字）。
- 用法: 安装 Xposed 环境后安装 app-release.apk（README 提供下载链接），激活模块即可在目标 App 上查看当前顶层 Activity/Fragment/Dialog 与点击监听。
- 限制: 依赖 Xposed/LSPosed 环境；README 极简，仅功能截图与下载链接；需 Root/Xposed 框架。
- 验证: README 简短（模块说明+下载+3 张功能图），自洽。
- 验证状态: 文档/源码分析