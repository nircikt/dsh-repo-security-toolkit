# pilif/tempalias

- 来源: https://github.com/pilif/tempalias
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/pilif/tempalias/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: tempalias.com 后端源码——创建任意邮箱地址的临时别名，别名在设定时间或收到设定数量邮件后自毁。Node.js 实现，含 SMTP 代理（lib/tempalias_smtp.js）、别名模型（lib/tempalias.js）、Web 服务/前端（node-paperboy、Sammy），Redis 存别名；Web 服务 localhost:8080、SMTP 代理 localhost:2525；REST `POST /aliases {target,days,max-usage}`；garbage_collect.js 定期清过期别名。
- 用法: 需 node + redis + 无认证 SMTP smarthost；`git submodule update --init`；复制 config.ini.template 为 config.ini；`node tempalias.js`；每 30 分钟跑 garbage_collect.js。
- 限制: 依赖旧版 node/redis；SMTP 需 smarthost；MIT（lib/uuid.js 双许可）。
- 验证: 文档/源码分析（仅采集 README，未部署）。