# assetnote/nowafpls

- 来源 URL: https://github.com/assetnote/nowafpls
- 采集方式: web_fetch https://raw.githubusercontent.com/assetnote/nowafpls/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Burp 插件（Jython，~80 行 Python），利用多数 WAF 对请求体处理上限的局限，在 repeater 中向 HTTP 请求（POST/PUT/PATCH 等带 body）前置垃圾数据绕过 WAF：WAF 只分析前 X KB，超出部分直接放行。可按预设量或 Custom 任意量插入，自动适配 URLEncoded/XML/JSON。附各 WAF 请求体检查上限表（Cloudflare 128KB、AWS WAF 8–64KB、Akamai 8–128KB、Azure 128KB、Barracuda 64KB 等）。有 Caido 版。
- 用法要点: 装 Jython 的 Burp → Extensions→Add→Python 选 nowafpls.py；请求送 repeater→光标定位→右键 Extensions→nowafpls→选垃圾数据量→OK。
- 限制: 仅对带 body 请求有效；对无 body 或流式/分块 WAF 可能无效；依赖 WAF 存在请求体大小上限；Jython 版 Burp。
- 验证状态: ok（README 完整抓取）