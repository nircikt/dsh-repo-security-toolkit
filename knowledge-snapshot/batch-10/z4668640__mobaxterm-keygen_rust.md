# 知识卡片：z4668640/mobaxterm-keygen_rust

- 来源：https://raw.githubusercontent.com/z4668640/mobaxterm-keygen_rust/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
MobaXterm License Generator（Rust）：命令行工具，生成 MobaXterm 的 `Custom.mxtpro` 许可证文件。由作者 Double Sine 的原版转换而来。特性：生成 Professional 许可证、轻量快速（原生编译二进制）、运行时无依赖。

## 用法要点
- 构建：需 Rust；`git clone` → `cargo build --release`，产物在 `target/release/`（Windows `target\release\MobaXterm-Keygen.exe`）。
- 使用：`./MobaXterm-Keygen -n "Your Name" -v "Version"`（`-n/--username`、`-v/--version` 均必填），在当前目录生成 `Custom.mxtpro`。
- 安装：关闭 MobaXterm → 把 `Custom.mxtpro` 复制到安装目录（如 `C:\Program Files (x86)\Mobatek\MobaXterm`）→ 重启即加载为 Professional。

## 限制
- 许可证 GPLv3。
- README 声明仅用于教育目的，请支持官方软件；已有 `Custom.mxtpro` 请先备份。
- 面向本人环境的教育/研究使用。
- 未在本机构建/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机构建（shell 不可用）。