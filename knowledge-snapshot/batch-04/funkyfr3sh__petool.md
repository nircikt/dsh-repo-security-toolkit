# funkyfr3sh/petool

- 来源: https://github.com/funkyfr3sh/petool
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/funkyfr3sh/petool/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 重建与打补丁 32 位 Windows PE 程序的工具集。子命令含 dump（节信息）、genlds（生成 GNU ld 脚本）、pe2obj（PE→win32 目标文件）、patch（应用 .patch 节补丁）、setdd/setvs/setsc/setts（改 PE 头 DataDirectory/节属性/时间戳）、export/import、re2obj、genmak/gensym/genprj/genpatch/genproxy（生成项目、符号、补丁宏、代理 DLL 工程）。提供 C/C++、NASM、GNU as 宏（CALL/DETOUR/HOOK/SETINST/LJMP/SJMP/CLEAR/SETDWORD 等）。
- 用法:
  - 构建: `make`（需 GNU make/cc，C99）
  - 生成工程: `petool <exe>`（或拖放 exe 到 petool.exe），随后 `make` 重链接
  - 打补丁: 用宏（如 `CALL(0x410000, _doMagic);`），`patch` 命令读 .patch 节写回，最后用 GNU strip 去除 patch 节
- 限制: 仅支持 32 位 PE；需 C99 工具链；标签需 `_` 前缀、C++ 函数用 EXTERN_C；运行期打补丁不推荐。
- 验证: README 详尽（工具列表、构建、宏用法与示例、patch 节格式），内容自洽。
- 验证状态: 文档/源码分析