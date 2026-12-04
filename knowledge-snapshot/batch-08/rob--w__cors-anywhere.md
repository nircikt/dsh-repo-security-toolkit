# rob--w/cors-anywhere

- 来源: https://github.com/Rob--W/cors-anywhere
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:49+08:00
- 能力: NodeJS 代理，给被代理请求添加 CORS 头。代理 URL 取自路径，校验后代理；协议部分可选（默认 http，端口 443 时默认 https）。除 cookie 外不限方法/头；可配置 requireHeader 避免浏览器直接访问、originBlacklist/Whitelist、removeHeaders、setHeaders、corsMaxAge、rate limit、getProxyForUrl 等。
- 用法: `var cors_proxy = require('cors-anywhere'); cors_proxy.createServer({originWhitelist:[], requireHeader:['origin','x-requested-with'], removeHeaders:['cookie']}).listen(port, host)`；请求如 `http://localhost:8080/http://google.com/`。环境变量 `PORT`、`CORSANYWHERE_WHITELIST`、`CORSANYWHERE_BLACKLIST`、`CORSANYWHERE_RATELIMIT`。
- 限制: 2021-02 起公共演示服务器需 opt-in（见 issue #301）；若面向公网必须白名单或限流，防止变成开放代理；Heroku AUP 禁开放代理。
- 验证: HTTP 200，README 含示例与选项说明。