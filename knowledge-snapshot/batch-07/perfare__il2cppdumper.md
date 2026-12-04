# perfare/il2cppdumper

- 来源: https://github.com/Perfare/Il2CppDumper
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/perfare/il2cppdumper/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: Unity il2cpp 逆向工具。还原 DummyDll（除代码外，可提取 MonoBehaviour/MonoScript），支持 ELF/ELF64/Mach-O/PE/NSO/WASM，Unity 5.3–2022.2；生成 IDA/Ghidra/Binary Ninja 脚本与 il2cpp.h 结构头、stringliteral.json；支持内存 dump 的 libil2cpp.so 绕过保护、简单 PE 保护绕过。
- 用法: 运行 `Il2CppDumper.exe <executable-file> <global-metadata> <output-directory>` 或 GUI 选 il2cpp 可执行文件与 global-metadata.dat；输出 DummyDll（用 dnSpy/ILSpy 看）、ida.py/ida_withStruct.py、ghidra.py、il2cpp.h、script.json 等；config.json 配置；GameGuardian/Zygisk-Il2CppDumper 配合脱壳。
- 限制: 元数据被混淆/加壳时超出范围（需先脱壳）；仅供授权分析；与 Unity 无关联。
- 验证: 文档/源码分析（仅采集 README，未运行）。