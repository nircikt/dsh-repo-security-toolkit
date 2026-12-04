# ben-sb/javascript-deobfuscator

- 来源 URL: https://github.com/ben-sb/javascript-deobfuscator
- 采集方式: web_fetch https://raw.githubusercontent.com/ben-sb/javascript-deobfuscator/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 通用 JavaScript 反混淆器；解包字面量数组并替换引用、移除简单/数组/算术代理函数、化简算术表达式与字符串拼接、重命名不可读十六进制标识符（_0xca830a）、计算属性转静态成员表达式、代码美化；在线版 deobfuscate.io。
- 用法要点: `npm install js-deobfuscator`（本地 import）或 `npm install -g js-deobfuscator` 用 CLI；`js-deobfuscator -i input.js -o output.js [-m]`（-m 解析 ESModule）；Config 可开关 arrays/proxyFunctions/expressions/miscellaneous 各组选项。
- 限制: 针对常见混淆，非专用（Obfuscator.io 专用见 ben-sb/deobfuscator-io）；复杂/自定义混淆可能无效。
- 验证状态: ok（README 抓取成功，HTTP 200）