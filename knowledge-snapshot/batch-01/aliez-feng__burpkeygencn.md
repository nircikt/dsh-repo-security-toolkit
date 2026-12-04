# aliez-feng/burpkeygencn

- 来源 URL: https://github.com/aliez-feng/burpkeygencn
- 采集方式: web_fetch https://raw.githubusercontent.com/aliez-feng/burpkeygencn/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Burp Suite 注册机 & 汉化工具（Java Agent 字节码注入）。自动生成许可证与激活响应并一键启动 Burp；实时汉化界面（5000+ 翻译规则，字面量映射+正则兜底两级策略+双层 LRU 缓存）；修复 Intruder 中文乱码（ASM Hook AbstractDocument.insertString）；自动更新检查；优先使用目录内 jre/bin/java。
- 用法要点: GUI `java -jar BurpKeygenCN.jar -r`（放 burpsuite_*.jar 同级，运行→手动激活→粘贴许可证→激活请求→注册机生成激活响应）；一键启动 `java -jar BurpKeygenCN.jar`；命令行挂 Agent `java -javaagent:BurpKeygenCN.jar=hanzify -jar burpsuite_pro.jar`（参数 hanzify/debug）；自定义翻译 cn.txt/white.txt（Tab 分隔，正则支持 $1）；JDK 11+，Win/macOS/Linux。
- 限制: 仅供学习交流、禁非法用途与贩卖；需 JDK 11+；调试模式勿常开（占性能）；依赖 Burp 版本适配。
- 验证状态: ok（README 完整抓取）