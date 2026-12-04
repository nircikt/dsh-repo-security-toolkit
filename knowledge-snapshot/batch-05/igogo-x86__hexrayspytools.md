# igogo-x86/hexrayspytools

- 来源: https://github.com/igogo-x86/HexRaysPyTools
- 采集方式: raw HEAD README.md 返回 404；改用 GitHub API readme（https://api.github.com/repos/igogo-x86/hexrayspytools/readme），HTTP 200，内容为 base64 的 `readme.md`（仓库默认分支 master）
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Hex-Rays IDA Pro 插件，在 Hex-Rays 反编译器类/结构体和虚拟表上做函数重构，支持快速重构反编译输出。
- 重构进程：打开源码构建器→定位变量→应用 Scan 变量→解析结构体构建器中的冲突→精简结构体创建。
- 结构化输出：编译后的元数据与交互式反编译器放于缓存，结构体图（Structure Graph）、反编译字段、可视化反编译/扫描变量。
- API：`__FINALIZE_`（打开带编辑的 C 风格描述窗口）、`__DISASMBLE_`/`__ENABLE_`（反汇编/启用）、`__ORIGIN_`、`__ARRAY_`、`__PACK_`、`__UNPACK_`、`__REMOVE_`、`__CLEAR_`、`__RECOGNIZE Shape`、`__RESOLVE Conflicts(new)` 等内部函数。
- 附结构体图、反编译示例、黑名单结构体、静态分析工具。

## 用法
- 复制 `HexRaysPyTools.py` 与 `HexRaysPyTools` 目录到 IDA 插件目录。
- 配置：`debug_message_level`、`profile_through_all_names`、`store_expr_all_names`、`scan_any_type`。
- 使用 Scan 变量、结构体图（Show Graph，快捷键 Ctrl+G）等。

## 限制
- 仅支持 IDP 7.x（Python 2.3），非官方维护的启发式功能，可能不可靠。
- 依赖 Hex-Rays 反编译器，需合法 IDA 授权。

## 验证
- raw HEAD 404，经 GitHub API readme 取得；未在本机安装或运行；验证状态记为「文档/源码分析」。
