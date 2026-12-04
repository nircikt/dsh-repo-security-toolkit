# decalage2/oletools

- 来源 URL: https://github.com/decalage2/oletools
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/decalage2/oletools/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: Python 工具包，分析 Microsoft OLE2 文件（Structured Storage / Compound Document，如 Office 97-2003 文档、MSI、Outlook 消息）以及 RTF 与 OpenXML(OOXML) 文件（Office 2007+、XPS、MSIX），主要用于恶意文档分析、取证与调试，基于 olefile 解析器。恶意文档分析工具：`oleid`（检测恶意文件常见特征）、`olevba`（提取分析 VBA 宏源码，支持 OLE 与 OpenXML）、`MacroRaptor`/`mraptor`（检测恶意 VBA）、`msodde`（检测提取 DDE/DDEAUTO 链接）、`pyxswf`（检测分析嵌入的 SWF）、`oleobj`（提取 OLE 嵌入对象）、`rtfobj`（提取 RTF 嵌入对象）。结构分析工具：`olebrowse`（GUI 浏览）、`olemeta`（元数据）、`oletimes`（时间戳）、`oledir`（目录条目）、`olemap`（扇区映射）、`ftguess`（文件格式/容器识别）、`clsid`、`crypto`。可检测、提取并分析 VBA 宏、OLE 对象、Excel 4 宏（XLM）与 DDE 链接。
- 用法要点: `pip install -U oletools[full]`（`[full]` 含 XLMMacroDeobfuscator 等可选依赖，Windows 直接 `pip install -U oletools[full]`，Linux/Mac 加 `sudo -H`）；安装后生成 `olevba`、`mraptor`、`rtfobj` 等命令行脚本；开发版 `pip install -U https://github.com/decalage2/oletools/archive/master.zip`。文档在 GitHub wiki。
- 限制: 面向恶意文档分析，处理可疑样本须在安全环境；可选依赖需 `[full]`；与 BeCubed Software 的 OLETools 无关；BSD 风格许可，`olevba` 含 MIT 许可的 officeparser 修改代码；主要针对 OLE/OOXML/RTF 格式。
- 验证: README 抓取成功 HTTP 200，含版本更新记录、工具清单、安装方式与被广泛采用的项目列表。
- 验证状态: ok（README 抓取成功，HTTP 200）
