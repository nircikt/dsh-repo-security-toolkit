# horsicq/x64dbg-plugin-manager

- 来源: https://github.com/horsicq/x64dbg-plugin-manager
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/horsicq/x64dbg-plugin-manager/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:23+08:00
- 能力: x64dbg 插件管理器。GUI（x64plgmnrg）与控制台（x64plgmnrc）两种形态：设置 x64dbg 根路径、从服务器更新插件列表、列出插件、安装最新版 x64dbg 与指定插件。
- 用法:
  - 控制台: `x64plgmnrc.exe -G "C:\x64dbg_root"`（设根路径）、`-U`（更新列表）、`-S`（列插件）、`-i x64core`（装最新 x64dbg）、`-i AdvancedScript`（装插件）
  - 构建（Windows）: VS2013 + Qt 5.6.3(x86) + 7-Zip，改 build_win32.bat 变量后运行
  - 新增插件: 向 x64dbg/PluginManager 的 list.json 提 PR
- 限制: 下载页为 Beta tag；构建需旧工具链（VS2013/Qt5.6.3）；插件列表维护在上游 x64dbg/PluginManager 仓库。
- 验证: README 含下载、控制台示例、构建步骤、贡献方式与截图，自洽。
- 验证状态: 文档/源码分析