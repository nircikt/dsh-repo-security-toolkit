# strazzere/android-unpacker

- 来源: https://github.com/strazzere/android-unpacker
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: Defcon 22「Android Hacker Protection Level 0」配套脱壳工具集。含 AHPL0 幻灯片、gdb-scripts/（bash+gdb/adb 脱 Bangcle/SecShell）、native-unpacker/（原生脱 APKProtect/Bangcle/LIAPP/Qihoo，无需 gdb）、hide-qemu/（隐藏 qemu/调试器对抗 APKProtect）、corellium-android-unpacking/（动态自动化脱壳）。
- 用法: 按目录选用；gdb-scripts 需 gdb+adb；native-unpacker 直接原生运行；用于恶意样本逆向与加壳 App 分析。
- 限制: 仅教育/研究用途，作者不承担责任；工具较老（2014-2020），针对旧版加固；Apache-2.0。
- 验证: README 目录说明齐全，raw HEAD 200。