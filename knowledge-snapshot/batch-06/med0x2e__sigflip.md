# med0x2e/sigflip

- 来源: https://github.com/med0x2e/SigFlip
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 6. 破解 / Keygen / 授权 / 补丁

## 能力
SigFlip：修补 Authenticode 签名的 PE 文件（exe/dll/sys 等）而不破坏现有签名——通过向 PE 的 WIN_CERTIFICATE 证书表嵌入数据（随机数据/shellcode）改变文件校验/哈希，同时保持签名、完整性校验与功能不变。SigInject：加密并注入 shellcode 到 PE 的 [WIN_CERTIFICATE] 证书表，打印解密密钥，配合 BOF/C/C# 加载器 SigLoader 使用，保持签名与证书有效性。SigLoader：读取 SigInject 生成的 PE 与解密密钥，提取解密 shellcode 并以 Early Bird QueueUserAPC 注入牺牲进程。三者均可用 BOF 与 .NET 程序集（.NET 下 SigInject 作为 SigFlip -i 实现）。原理：Authenticode 哈希计算排除 checksum、证书表 RVA/Size、属性证书表等字段，故可改这些字段而不破坏签名。

## 用法
- 编译 BOF: `i686-w64-mingw32-gcc -c sigflip.c -o sigflip.x86.o` / `x86_64-w64-mingw32-gcc -c sigflip.c -o sigflip.x64.o` / 同理 SigLoader；.NET 用 VS 或 csc.exe
- Cobalt Strike BOF: `SigFlip "<PE_FILE_PATH>" "<OUTPUT_PE_PATH>"`；`SigInject "<PE> <OUT>" "<SHELLCODE>"`；`SigLoader <PE> <KEY> <SPAWNTO> <PARENT_PID>`
- Execute-Assembly: `execute-assembly SigFlip.exe -b <in> -o <out>`；`SigFlip.exe -i <in> -s <sc.bin> -o <out> -e <key>`；`SigLoader.exe -f <pe> -e <key> -pid <pid>`

## 限制
- 属对抗/持久化/横向/白名单绕过技术（README 称 APT#10 使用），仅限授权红队/研究环境。
- 依赖系统未打 MS13-098 补丁且注册表 EnableCertPaddingCheck 未设置；目标加固后会优雅退出。
- 证书数据不会被加载器映射进地址空间，需自定义加载器提取。
- mingw-64 >= v9 可能崩溃 beacon。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未编译/运行。