# cheat-engine/cheat-engine

- 来源 URL: https://github.com/cheat-engine/cheat-engine
- 采集方式: web_fetch https://raw.githubusercontent.com/cheat-engine/cheat-engine/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 面向游戏/应用修改的开发环境（内存扫描/编辑、调试器、反汇编、Lua 脚本、speedhack、D3D overlay、Mono/.NET/Java 支持、VEH 调试、内核模式功能等，通过编译各子项目启用）。
- 用法要点: 下载最新 Release 或用 Lazarus 2.2.2 构建：`Project->Open Project` 选 `Cheat Engine/cheatengine.lpi` → `Run->Build`(Shift+F9)；按需编译 speedhack.lpr/luaclient.lpr/DirectXMess.sln/DotNetcompiler.sln/monodatacollector.sln/dotnet*.sln/cejvmti.sln/tcclib.sln/vehdebug.lpr/dbkkernel.sln（.sln 需 VS2017）；Windows 下 IDE 调试需管理员。
- 限制: 主要 Windows；内核驱动需无签名启动或自签；仅供个人 modding。
- 验证状态: ok（README 抓取成功，HTTP 200；内容为构建说明）