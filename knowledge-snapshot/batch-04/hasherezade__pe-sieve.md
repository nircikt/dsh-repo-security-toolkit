# hasherezade/pe-sieve

- 来源: https://github.com/hasherezade/pe-sieve
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hasherezade/pe-sieve/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:22+08:00
- 能力: PE-sieve —— 检测系统运行恶意软件并收集可分析材料的轻量引擎（BSD-2-Clause，Windows）。扫描单个进程，识别并 dump 植入物：被替换/注入 PE、shellcode、hook、内存补丁；检测 inline hooks、Process Hollowing、Process Doppelgänging、Reflective DLL Injection 等。可构建为 EXE 或 DLL，DLL 暴露简单 API 便于集成。基于 libPEConv。工具家族：HollowsHunter（多进程/全系统）、MalUnpack（快速脱壳）。
- 用法:
  - 递归克隆: `git clone --recursive https://github.com/hasherezade/pe-sieve.git`
  - 获取: releases、Chocolatey（pesieve）、Scoop；Wiki 提供构建与 FAQ
- 限制: 仅 Windows；单次扫描单进程（多进程用 HollowsHunter）；详细用法在 Wiki。
- 验证: README 含介绍、检测能力、API、工具家族、clone/build 方式，自洽。
- 验证状态: 文档/源码分析