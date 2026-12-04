# mandiant/capa

- 来源: https://github.com/mandiant/capa
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
capa 检测可执行文件中的能力。对 PE、ELF、.NET 模块、shellcode、沙箱报告运行，给出程序"能做什么"的判断（如后门、安装服务、HTTP 通信等），输出 ATT&CK 战术/技术与 capability 命名空间。支持动态能力检测（CAPE `.json/.json.gz`、DRAKVUF `.log/.log.gz`、VMRay `.zip`）。规则仓库 mandiant/capa-rules。有 capa Explorer Web（在线/可离线单 HTML）、IDA Pro 插件（capa explorer）、Ghidra 集成（PyGhidra 后端 + capa explorer for Ghidra）。可作为库集成或独立 CLI。

## 用法
- 下载 release 独立二进制，命令行运行：`capa.exe suspicious.exe`、`capa.exe suspicious.exe -vv`（逐条证据）
- 库集成见 doc/installation.md
- 沙箱动态: 提交文件到 CAPE/DRAKVUF/VMRay，用返回报告 `capa xxx.json`
- 文档: doc/usage.md、doc/installation.md、doc/limitations.md、doc/faq.md

## 限制
- 对已加壳样本静态分析结果可能误导/不完整，README 建议先脱壳或走沙箱动态。
- 规则质量决定结果，需学习/贡献 capa-rules。
- 独立二进制与库安装方式不同。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未运行。许可证 Apache-2.0。