# orapouso/node-10minutemail

- 来源: https://github.com/orapouso/node-10minutemail
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/orapouso/node-10minutemail/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:50+08:00
- 能力: Node.js 库，封装 10minutemail.com，创建并轮询临时邮箱。返回 EventEmitter，事件 `address`（拿到地址，存 mail.address）、`mail`（收到邮件）、`count`（每次计数）；方法 start()/stop()；选项 {timeout, startup}。
- 用法: `npm install 10minutemail`；`var mail = minutemail({timeout:10000, startup:true})`；`mail.on('address'|'mail'|'count', ...)`。
- 限制: 依赖 10minutemail.com 站点结构（易变）；一次性邮箱仅测试用途。
- 验证: 文档/源码分析（仅采集 README，未安装）。