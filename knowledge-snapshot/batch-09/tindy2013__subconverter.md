# tindy2013/subconverter

- 来源: https://github.com/tindy2013/subconverter
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 代理订阅格式转换后端。支持 Clash/ClashR/Quantumult(QX)/Loon/SS(SIP002)/SS Android/SSD/SSR/Surfboard/Surge2-4/V2Ray 等互转（Telegram HTTP/Socks5 仅作源）；`/sub?target=&url=&config=` 接口；多订阅用 `|` 合并后 URLEncode；外部配置；Gist 自动上传（gistconf.ini token + upload=true）。
- 用法: 运行后访问 `http://127.0.0.1:25500/sub?target=clash&url=<urlencoded>`；Docker README 见 README-docker.md；进阶见中文文档。
- 限制: 见 LICENSE；config 与 url 需 URLEncode；Telegram 链接可加 &remark。
- 验证: raw HEAD 200，含支持类型表/快速/进阶/自动上传。