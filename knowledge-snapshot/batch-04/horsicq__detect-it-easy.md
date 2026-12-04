# horsicq/detect-it-easy

- 来源: https://github.com/horsicq/detect-it-easy
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/horsicq/detect-it-easy/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:23+08:00
- 能力: Detect It Easy (DiE) —— 跨平台文件识别与静态检查工具（Windows/Linux/macOS），面向恶意软件分析、安全审计、逆向工程、取证。原生格式解析 + 可扩展 DiE-JS 分析层；PE 启发式引擎（DosX 维护）覆盖 .NET 混淆/反分析、原生反分析（PEB/调试寄存器/TF）、原生异常（自修改 stub、不透明分支、多态控制流）、加壳/加密壳（含 Scylla/ImpRec/OllyDump 痕迹）、许可/DRM（SteamStub/Denuvo 标记）、格式完整性、调试残留、恶意软件特征（NjRAT/AsyncRAT/Gh0st/WannaCry/Ramnit 等家族 + KPA 已知明文 XOR 攻击提取隐藏 payload）、工具链推断、文件名异常。启发式结果独立标注 (Heur)。支持 PE/ELF/APK/IPA/JAR/ZIP/DEX/MACH/M-NPM 等。同 GUI 集成 NFD、YARA（内置 basic/enhanced 启发式规则）、PEiD 兼容库。
- 用法:
  - 三个版本: die（GUI）、diec（CLI 批量）、diel（轻量 GUI）；用法见 docs/RUN.md
  - 安装: Windows Chocolatey/Microsoft Store；Linux Parrot/AUR/OBS/REMnux；Telegram bot @detectiteasy_bot
  - Docker: `git clone --recursive ... && docker build . -t horsicq:diec`
  - 规则编写: DiE-JS（ES5），`meta()` + `detect()` + `return result()`，签名语法见 help/Signatures.md；`--heuristicscan --verbose` 看完整报告
- 限制: 非 antivirus，无实时防护；clean 报告仅表示静态规则未命中；detectiteasy.com 为假冒站点勿用；dbs_min 为生成物勿手改；规则贡献要求可复现样本。
- 验证: README 极详尽（启发式引擎逐 pass 说明、示例输出、规则剖析、安装、用例），内容自洽。
- 验证状态: 文档/源码分析