# joxeankoret/diaphora

- 来源: https://github.com/joxeankoret/diaphora
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/joxeankoret/diaphora/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 最先进的程序 diff（bindiff）工具，作为 IDA Pro 插件运行（Diaphora διαφορά，希腊语「差异」），2015 年发布，持续维护，已移植到 IDA 6.8–9.5 各小版本。
- 常规 bindiff 功能：汇编 diff、控制流图 diff、符号名/注释移植、手动匹配、相似度计算、批处理自动化、调用图匹配、基于图论/汇编/字节/函数特征的启发式。
- 独有功能：结构体/枚举/联合/typedef 移植、潜在已修复漏洞检测（patch diff）、编译单元支持、微码支持、并行 diff、伪代码启发式、伪代码补丁生成、带语法高亮的伪代码 diff、脚本化导出与 diff。

## 用法
- 安装：Hex-Rays 插件管理器 `hcli plugin install https://github.com/joxeankoret/diaphora/archive/refs/tags/3.5.0.zip`，或手动放入 `plugins/` 目录。
- 支持 IDA >= 7.4（Python 3.x，最后测试 Python 3.11）。
- 自动化与加速见 wiki：https://github.com/joxeankoret/diaphora/wiki。

## 限制
- 许可证：AGPL（公司若不允许可购买商业许可）。
- 依赖 IDA Pro 与 Hex-Rays 反编译器，需合法授权。
- 面向二进制补丁对比/漏洞研究。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
