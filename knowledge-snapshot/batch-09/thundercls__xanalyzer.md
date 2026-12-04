# thundercls/xanalyzer

- 来源: https://github.com/thundercls/xanalyzer
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: x64dbg 插件，对调试目标做静态 API 调用分析（基于 APIInfo 插件改进）。13000+ API 定义（近 200 DLL）、函数/参数/数据类型/循环识别、间接调用智能跟踪、用户可维护 .api/.h 定义文件；命令 xanal selection/function/module 与 xanalremove。
- 用法: 下 release，解压 apis_def.zip，把 xAnalyzer.dp32/dp64 与 apis_def 复制到 x64dbg 插件目录；Plugins 菜单使用；可配 Automatic/Extended/Undefined 分析。
- 限制: 仅 x86/x64 Windows；扩展分析耗内存；若干已知限制（嵌套调用/循环检测/多点文件名等）；见 LICENSE。
- 验证: README 功能/安装/配置/用法/定义文件/版本史齐全，raw HEAD 200。