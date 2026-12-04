# rizinorg/rizin

- 来源: https://github.com/rizinorg/rizin
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:49+08:00
- 能力: 逆向工程框架，radare2 的 fork，侧重易用性、功能与代码整洁。可分析二进制、反汇编、调试、取证、可脚本化命令行十六进制编辑器、打开磁盘文件。广泛操作系统/架构/文件格式支持；附 rz-bin/rz-ar/rz-asm/rz-diff/rz-hash/rz-gg/rz-find/rz-sign/rz-ax/rz-run 工具；通过 rzpipe 与 Python/Haskell/OCaml/Ruby/Rust/Go 脚本交互。
- 用法: `meson setup build && meson compile -C build && sudo meson install -C build`；进入 `rizin` 交互；卸载 `sudo ninja -C build uninstall`；安装见 rizin.re/install。
- 限制: GPLv3 家族；构建需 meson≥0.55；官方书在 book.rizin.re。
- 验证: HTTP 200，README 含安装/构建/支持特性长列表。