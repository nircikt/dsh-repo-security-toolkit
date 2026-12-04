# 知识卡片：radareorg/radare2

- 来源：https://api.github.com/repos/radareorg/radare2/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:50:00+08:00

## 能力
完整重写的 radare，提供库、工具与插件简化逆向。可编辑本地硬盘文件、查看内核内存、调试程序（本地或远程 gdb/windbg），支持脚本（嵌入式 JavaScrippt 或 r2pipe），宽架构支持，可分析/模拟/调试/修改/反汇编任意二进制。

## 用法要点
- 安装：下载 Releases 二进制，或 `git clone https://github.com/radareorg/radare2 radare2/sys/install.sh` 后 `sys/install.sh`（acr+make+symlink；meson/ninja 与 make 也支持）。
- Nix：`dist/nix/README.md`；Windows 用 `.bat` 脚本与 msvc。
- 插件：iaito（Qt 图形界面）、keystone（汇编）、r2ai（AI 反编译）、r2ghidra（Ghidra 反编译）、r2frida（Frida 插件）、r2pipe（脚本）、r2warp（WARP）、goresym、r2yara、radinus2、r2sarif、r2hermes、r2renf、r2unity、warrp 等。
- 包管理：`r2pm -s <word>` 搜索、`r2pm -Uci <pkg>` 更新清理、`r2pm -u <pkg>` 卸载、`r2pm -l <pkg>` 列出。
- 常用：`r2 /bin/ls`、`aaa`、`afl`、`px32`、`s sym.main`、`pdf`、`oo+;w hello`、`q`。

## 限制
- 主体 LGPLv3，插件可各自不同许可（`r2 -L` 查看）。
- 当前 master 6.2.7，下一发布 6.2.8。
- 支持平台与架构极广，但部分插件依赖外部工具。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。