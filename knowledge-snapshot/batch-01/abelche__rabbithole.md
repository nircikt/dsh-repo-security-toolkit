# abelche/rabbithole

- 来源 URL: https://github.com/abelche/rabbithole
- 采集方式: web_fetch HEAD README.md 404 → web_fetch https://api.github.com/repos/abelche/rabbithole/readme (HTTP 200, base64 解码)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 用 Rust 写的 SOCKS5 代理池服务。从 fofa/zoomeye/quake 等资产测绘 API 搜索公共 SOCKS5 代理，启动带认证的本地 SOCKS5 代理池服务（默认 0.0.0.0:7777）。支持 fofa email/token、zoomeye token、quake token、zone 过滤（0 仅国内/1 仅海外/2 排除国内/3 全国内/4 全部）、延迟测试地址与超时、search-size/page-size、reconnect 间隔。
- 用法要点: `rabbithole -L socks5://user:pass@0.0.0.0:45678` 启动带认证；`rabbithole -L socks5://0.0.0.0:7777` 无认证；`rabbithole -L socks5://user:pass@0.0.0.0:7777 --fofa-email <EMAIL> --fofa-token <TOKEN> --zoomeye_token <TOKEN> --quake-token <TOKEN>`；`--search-proxy socks5://127.0.0.1:7890` 指定测绘 API 出口；`-h` 帮助。
- 限制: 依赖 fofa/zoomeye/quake 等第三方测绘 API 的 token 与配额；公共代理质量不稳定；README 为 Readme.md（非 README.md）故 HEAD 404，走 API 获取。
- 验证状态: ok（经 api.github.com 回退获取，base64 解码成功）