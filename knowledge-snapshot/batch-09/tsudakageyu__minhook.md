# tsudakageyu/minhook

- 来源: https://github.com/tsudakageyu/minhook
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: Windows 平台极简 x86/x64 API Hooking 库（C，BSD-2-Clause）。提供 MH_CreateHook/MH_EnableHook/MH_DisableHook/MH_QueueEnableHook/MH_ApplyQueued/MH_RemoveHook/MH_CreateHookApi(Ex)/MH_StatusToString 等；支持函数过小自动上方放跳板；v1.3.4 支持 VS2022/CMake/Clang/C++ 编译。
- 用法: vcpkg `vcpkg install minhook`；或源码加入工程；创建 hook + trampoline 后 enable。
- 限制: 仅 Windows x86/x64；BSD-2；README 主体为版本历史。
- 验证: raw HEAD 200。