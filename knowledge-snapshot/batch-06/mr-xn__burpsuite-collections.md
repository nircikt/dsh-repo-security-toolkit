# mr-xn/burpsuite-collections

- 来源: https://github.com/Mr-xn/Burp-Suite-collections
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 5. 抓包与流量改写

## 能力
BurpSuite 相关收集项目，插件主要为非 BApp Store（商店）来源的第三方插件合集，附汉化启动、Mac 一键 APP、GitHub Action 打包、Burp 使用书籍与教程。plugins 目录收录大量插件：越权/授权（AuthKit、AuthMatrix、AutorizePro、TokenTwin-Checker、BypassPro、BypassFuzzer-Burp）、SQLi（DouSql、DetSql、SqlScout、sqlmap4burp++、xia_sql）、SSRF（Auto-SSRF、TProxer）、API/资产（APIKit、TsojanScan、BurpAPISecuritySuite、BurpAPIFinder、OneScan、domain_hunter_pro、sweetPotato、gatherBurp）、加解密（CloudX、CustomCrypto、BurpCrypto、autoDecoder、Galaxy、Burpy、burpJsEncrypter、jsEncrypter、Burp_AES_Plugin）、特定漏洞（FastjsonScan、BurpFastJsonScan、fastjsonScan、Log4j-check、Log4j2Scan、SpringScan、BurpShiroPassiveScan、shiro-check、struts_ext、TongWebEJBScan、burp-text4shell）、WAF 绕过（nowafpls、chunked-coding-converter、bypasswaf、charset_0.4.py）、验证码（captcha-killer、captcha-killer-modified、NEW_xp_CAPTCHA、reCAPTCHA、CaptchaDos）、MCP/AI（mcp-server 官方、BurpMCP-Ultra、Zack-AI-Scanner）、流量/协同（BurpHistory2Pcap、burp_history、passive-scan-client、LoggerPlusPlus、CaA、BurpExtractor）、辅助工具（knife、HackBar、HaE、BurpSuiteSharpenerEx、BurpCustomizer、Burp-Non-HTTP-Extension、burpFakeIP、interactsh-collaborator、JustC2file 等）。

## 用法
- 需先配置 Java 环境；插件在 plugins/ 目录加载
- Windows：双击 `创建桌面快捷方式.bat`（需 ANSI 编码+CRLF 换行）创建汉化桌面快捷方式；英文版用 `Create Desktop Link.bat`
- Mac 一键启动见 mac_app.md；自动打包见 update_jar.md
- 部分插件提供直接下载链接（FastjsonScan.jar、shiroPoc jar 等）

## 限制
- README 声明仅用于 burpsuite 插件学习研究，已因 DMCA 删除破解相关文件，不再提供破解版。
- 插件质量/维护状态参差，各插件有其原出处与依赖。
- 严禁用本项目资源进行非法测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未加载插件/运行。