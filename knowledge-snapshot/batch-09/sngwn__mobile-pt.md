# sngwn/mobile-pt

- 来源: https://github.com/sngwn/mobile-pt
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 移动端渗透测试工具集（Android/iOS/Flutter）。包含 docs/ 安全文档、frida-scripts/（SSL Pinning Bypass、Root/越狱检测绕过、反调试绕过、加密/网络监控、Flutter 专用脚本）、Applications/ 故意脆弱的样本 App（DIVA、InsecureBankv2、UnCrackable、OWASP GoatDroid）、books/ 参考书籍。覆盖信息收集→静态→动态→测试→报告方法论。
- 用法: 克隆后按 docs/android|ios|flutter 指南搭建环境；`./validate-environment.sh` 校验环境；frida-scripts 下按平台取脚本用 frida-tools 注入；样本 App 用于练习。
- 限制: 仅教育/授权测试用途；iOS 工具需 macOS + 越狱设备；Flutter 分析需 reflutter/reify；部分外网资源需科学上网。
- 验证: README 结构目录与脚本清单齐全，raw HEAD 200。