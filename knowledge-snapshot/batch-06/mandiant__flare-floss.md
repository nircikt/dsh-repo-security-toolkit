# mandiant/flare-floss

- 来源: https://github.com/mandiant/flare-floss
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
FLARE Obfuscated String Solver（FLOSS），用高级静态分析自动提取并反混淆恶意软件二进制中的所有字符串，用法类似 `strings.exe`。提取四类字符串：静态字符串（ASCII/UTF-16LE）、栈字符串（运行时栈构造）、紧字符串（栈上解码的特殊栈字符串）、解码字符串（函数内解码）。语言特定字符串提取支持 Go、Rust（识别无 NULL 终止/UTF-8 等编译器格式）。布局感知静态字符串：带文件结构上下文与标签（全局流行、开源库、专家规则）、PE section 范围、导入表注释、抑制与指令重叠的垃圾串、抑制全局流行/开源库串、高亮专家规则串。

## 用法
- 下载 release 独立可执行：`floss malware.exe`、`floss sample.exe -j`
- `--string-type stack tight -- suspicious.exe`（仅栈/紧串）
- `--no-string-type static -- backdoor.exe`（不取静态串）
- `floss -h`、`floss --print-completion bash/zsh/fish`
- `floss --html malware.exe > report.html`（单 HTML 报告）；或用托管 web viewer 上传 JSON
- scripts/ 有加载到 Binary Ninja / IDA Pro 的脚本

## 限制
- 针对 PE 恶意软件静态字符串为主，特定编译器/格式需参考 language_specific_strings 文档。
- tag 数据库与 FLIRT 签名用 Git LFS 跟踪，clone 需 Git LFS。
- 属静态分析，复杂混淆仍需配合其他工具。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未运行。许可证 Apache-2.0。