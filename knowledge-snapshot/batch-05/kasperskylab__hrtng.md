# kasperskylab/hrtng

- 来源: https://github.com/kasperskylab/hrtng
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kasperskylab/hrtng/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Kaspersky 的 hrtng IDA Pro 插件，集合逆向工作中实用工具与实验。
- 自动化：变量/结构体成员自动重命名、自动注释、枚举替换、COM 助手。
- 交互式伪代码变换：重命名/重类型辅助、reinterpret_cast、折叠选择、offsetof 转换等。
- 解密：字符串/数据/常量解密、堆栈字符串、数组字符串、批量字符串解密。
- 混淆处理：反编译混淆代码、隐藏变量赋值、API 名称哈希扫描、去扁平化、微码优化器/magic calls。
- 代码识别：微码签名、去内联检测、从 IDB 创建 PAT 模式。
- 类型管理、虚调用辅助、函数名/类型、IDA UI 改进、补丁（NOP、调试器/文件补丁、搜索并补丁、生成 DEC 文件）。
- 依赖 Hex-Rays 反编译器，支持最新 IDA，可用 IDA SDK >= 7.3 编译。

## 用法
- 克隆（含 cryptopp-cmake 子模块）：`git clone --depth=1 --recurse-submodules --shallow-submodules https://github.com/KasperskyLab/hrtng.git`。
- 编辑 `src/CMakeLists.txt` 设置 IDA SDK 路径与版本，`mkdir bld && cd bld && cmake <path-to/hrtng/src> && cmake --build . --config Release -j 4 --clean-first`。
- 将构建产物与 `apilist.txt`、`literal.txt` 复制到 `IDA_DIR/plugins`。

## 限制
- 许可证：GPL v3。
- 需 Hex-Rays 反编译器与 IDA Pro，需合法授权。
- 新功能针对当前 IDA 版本，旧版本可能未充分测试。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
