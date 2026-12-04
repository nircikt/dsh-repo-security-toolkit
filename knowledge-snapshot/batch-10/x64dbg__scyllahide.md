# 知识卡片：x64dbg/scyllahide

- 来源：https://raw.githubusercontent.com/x64dbg/scyllahide/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:48:00+08:00

## 能力
ScyllaHide：高级开源 x64/x86 用户态（ring 3）Anti-Anti-Debug 库，hook 各类函数隐藏调试痕迹。通过插件支持 OllyDbg v1/v2、x64dbg、Hex-Rays IDA v6（不支持）、TitanEngine v2；PE x64 调试经 x64dbg/IDA 插件完整支持。也提供独立命令行版本，可注入任何被调试进程，不限于所列调试器。源自 NtQuery/ScyllaHide 分叉。

## 用法要点
- 作为 x64dbg/OllyDbg/IDA 插件使用，或独立命令行注入任意被调试进程。
- 内核态（ring 0）反反调试不在此范围，需用 TitanHide。
- 详细文档见 ScyllaHide.pdf（release 下载）。

## 限制
- 许可证 GNU GPL v3。
- 仅用户态；IDA v6 不支持，需 kernel 模式另用 TitanHide。
- 仅用于本人授权的调试/逆向研究。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机使用（shell 不可用）。