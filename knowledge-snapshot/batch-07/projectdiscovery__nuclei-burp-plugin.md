# projectdiscovery/nuclei-burp-plugin

- 来源: https://github.com/projectdiscovery/nuclei-burp-plugin
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/projectdiscovery/nuclei-burp-plugin/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: Burp Suite 插件（Nuclei Template Generator），辅助生成 nuclei 模板：从 Proxy/Repeater 选中响应片段生成 Word/Binary matcher（自动设 part、附 Status matcher）、多行拆分；可增量加 matcher/request、CVE 自动填分类；Intruder 选中 payload 位置生成 request 模板（Battering ram/Pitchfork/Cluster bomb）；模板即时执行并生成 CLI 命令、历史命令可搜可重跑；YAML 自动补全/高亮；大量快捷键与标签页支持、深浅主题。
- 用法: `mvn clean package -DskipTests`（Maven 3.x + Java 11+）构建或下 release；Burp `Extender -> Add`（Java，选 .jar）或 BApp Store 搜 “Nuclei Template Generator Plugin” 安装；不需 Burp Pro；需本机有 nuclei 二进制。
- 限制: 需 Burp 与 nuclei；自动检测依赖 PATH（Burp 二进制可能读不到用户 PATH）；仅供授权测试；MIT。
- 验证: 文档/源码分析（仅采集 README，未安装）。