# lkimuk/reark

- 来源: https://github.com/lkimuk/ReArk
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
桌面端逆向与 AI 辅助分析工具，面向 HarmonyOS NEXT、Android、iOS。可打开 .hap/.app/.abc、.apk/.aab、.ipa，以及独立 PE/ELF/Mach-O 二进制做原生分析。功能：包结构与资源/签名/元数据浏览、ABC 字节码反汇编/反编译、Android manifest/权限/组件分析、iOS 签名证书链、十六进制/JSON/XML/媒体查看；原生二进制 header/section/import/export/重定位、安全缓解（ASLR/DEP/PIE/RELRO/canary/CFG）检查；HarmonyOS 签名与重打包；ReArk Agent（上下文问答、OpenAI 兼容端点与本地 Ollama、MCP Server 集成）；连接设备（HDC/ADB）安装、截图、UI 节点、日志、实时镜像与控制。1.2.0 新增 Frida 插桩、CPU 模拟、内存 dump、动态调试、APK 修改/重打包/对齐/签名/校验、Reproduction Mode。

## 用法
- 从 Releases 下载安装包（Windows 10+ x64 / macOS 14+ Apple Silicon；Linux 即将支持）
- 打开目标包 → 选择分析视图 / 设备工作流 / ReArk Agent 对话
- 构建（源码）: 见仓库构建说明

## 限制
- Linux 版未发布；设备动作依赖包格式、OS 版本与设备能力。
- 仅可用于合法授权的逆向、互操作研究、恶意分析与安全研究。
- 远程模型时避免提交机密/证书/用户数据。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 Apache 2.0。