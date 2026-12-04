# gaasedelen/patching

- 来源: https://github.com/gaasedelen/patching
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/gaasedelen/patching/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:19+08:00
- 能力: IDA Pro 交互式二进制打补丁插件。基于 Keystone 引擎 fork，支持 x86/x64 与 Arm/Arm64 汇编补丁，注入右键菜单动作：Assemble（实时编辑指令并提交）、NOP（单条/区间 NOP）、Force Conditional Jump（强制条件跳转）、Save & Quick Apply（应用补丁到可执行文件并保留 .bak）、Revert Patch（还原黄色补丁块）。需 IDA 7.6+ 与 Python 3。
- 用法:
  - 一键安装（IDA 控制台）: `import urllib.request as r; exec(r.urlopen('https://github.com/gaasedelen/patching/raw/main/install.py').read())`（macOS 加 cafile）
  - 手动: 从 releases 下载对应平台包解压到 IDA plugins 目录
  - 使用: 反汇编视图右键 → Assemble/NOP/Force Jump，Save 应用
- 限制: 需 IDA 7.6+ / Python 3；IDA 8.2 及以下不兼容 Python 3.11+；ARM/THUMB 正确性待完善；部分新指令 Keystone 不支持；还原补丁可能需人工修复分析状态。
- 验证: README 含概述、安装（easy/manual）、用法（各动作说明+截图）、已知缺陷、未来工作、作者，内容完整。
- 验证状态: 文档/源码分析