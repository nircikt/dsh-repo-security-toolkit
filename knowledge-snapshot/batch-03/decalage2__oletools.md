# decalage2/oletools

## 元数据
- **仓库**: decalage2/oletools
- **区间**: batch-03 第 93 个（84–125）
- **来源**: https://raw.githubusercontent.com/decalage2/oletools/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT（python-oletools 包；第三方目录各自许可）

## 能力
- Python 工具包，分析 Microsoft OLE2 文件（Structured Storage / Compound File Binary Format），如 Office 97-2003 文档、MSI、Outlook 消息，主要用于恶意软件分析、取证与调试；基于 olefile 解析器。
- 亦支持 RTF 与 OpenXML（OOXML）格式分析（Office 2007+、XPS、MSIX）。
- 恶意文档分析工具：
  - `oleid`：检测 OLE 文件中恶意文件常见特征。
  - `olevba`：提取并分析 VBA 宏源码（OLE 与 OpenXML）。
  - `MacroRaptor (mraptor)`：检测恶意 VBA 宏。
  - `msodde`：检测并提取 Office 文档、RTF、CSV 中的 DDE/DDEAUTO 链接。
  - `pyxswf`：检测、提取、分析 Office/RTF 中嵌入的 Flash (SWF) 对象。
  - `oleobj`：提取 OLE 文件中的嵌入对象。
  - `rtfobj`：提取 RTF 文件中的嵌入对象。
- 结构分析工具：`olebrowse`（GUI 浏览 OLE 流）、`olemeta`（标准属性元数据）、`oletimes`（创建/修改时间戳）、`oledir`（目录条目，含空闲/孤儿条目）、`olemap`（扇区映射）。
- 版本 v0.60.3（2025-05-22）：修复 olevba CLI 显示 ANSI 转义安全问题；加密文件口令上报日志、新增 `--decrypted_dir` 选项。
- 被 ACE、CAPE、Cuckoo、FLARE-VM、IntelOwl、Joe Sandbox、MalwareBazaar、VirusTotal 等大量项目/服务采用。

## 用法
```bash
# Linux/Mac
sudo -H pip install -U oletools[full]
# Windows
pip install -U oletools[full]
```
`[full]` 含 XLMMacroDeobfuscator 等可选依赖；轻量版去掉即可。开发版：`pip install -U https://github.com/decalage2/oletools/archive/master.zip`。
```bash
olevba document.docm
mraptor document.xlsm
oleid suspicious.doc
```

## 限制
- 主要面向 Windows 文档生态（OLE/RTF/OpenXML），对非 Office 格式支持有限。
- 部分功能（XLM 宏反混淆）依赖可选依赖 XLMMacroDeobfuscator；`--with-ms-excel` 需 pywin32 且仅 Windows。
- olevba 动态分析可能执行宏代码，分析不可信样本需在隔离环境。
- 维护为个人开源项目，无商业支持。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
