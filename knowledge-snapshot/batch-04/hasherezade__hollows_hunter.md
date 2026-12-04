# hasherezade/hollows_hunter

- 来源: https://github.com/hasherezade/hollows_hunter
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hasherezade/hollows_hunter/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:22+08:00
- 能力: 基于 PE-sieve 被动内存扫描器的命令行工具（BSD-2-Clause，Windows 平台）。识别并 dump 多种潜在恶意植入物：被替换/注入的 PE、shellcode、hook、内存补丁。相比 PE-sieve 仅能按 PID，Hollows Hunter 可按多种条件选择进程（PID 列表、名称列表、创建时间），不指定目标时扫描全部进程；支持 `/loop` 持续扫描与 `/etw` ETW 监听模式（仅 64 位）。
- 用法:
  - 递归克隆: `git clone --recursive https://github.com/hasherezade/hollows_hunter.git`
  - 获取: releases 下载或 Chocolatey（hollowshunter）；参数用 `/help` 或见 Wiki
- 限制: 仅 Windows；参数文档在 Wiki；依赖 PE-sieve 库版本。
- 验证: README 含工具说明、扫描条件、clone/构建/获取方式与徽章，自洽。
- 验证状态: 文档/源码分析