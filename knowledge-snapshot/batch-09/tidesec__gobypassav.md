# tidesec/gobypassav

- 来源: https://github.com/tidesec/gobypassav
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 基于 Go 的免杀技术合集与测试数据。16 种 API 免杀、8 种反沙盒检测、Go 编译选项影响（-s -w / -H=windowsgui / -race）、加壳对比（upx/shielden/VMProtect）、garble 混淆、9 种 shellcode 加密（XOR/Base64/AES/RC4/B85/八卦/3DES/RSA/ShellcodeUtils）、资源修改与伪造签名（SignThief）、隐藏窗口、x64 vs x86 架构影响；配套在线免杀平台 bypass.tidesec.com。
- 用法: 按目录取代码（SandBox/Encryption/HideWindow/SignThief 等）；参考编译命令 `go build -ldflags="-s -w"`；用 garble/upx 处理；shellcode 先加密运行时解密。
- 限制: 仅用于杀软技术研究/样本分析；VT 数据为历史快照；部分加壳/签名工具需自备；免杀效果随杀软更新变化。
- 验证: README 各章节与代码目录链接齐全，raw HEAD 200。