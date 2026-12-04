# viiprogrammer/getsms

- 来源: https://github.com/viiprogrammer/getsms
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: Node.js 接码平台 API 客户端模块。Promise 风格，支持 SMSActivate / SMSHub，基于 undici。方法 getBalance/getNumber/setStatus/getCode；完整错误码（BAD_KEY/NO_BALANCE/NO_NUMBERS/BANNED 等，BANNED 带 banTime/banDate/banTimestamp）。
- 用法: Node ≥12；`npm i getsms` 或 yarn；`new GetSMS({key,url,service})`；`await sms.getNumber('bd','mts',0)` → setStatus(1) → getCode → setStatus(6)。
- 限制: 需第三方接码账号与余额；见 FOSSA/许可；仅接码用途。
- 验证: raw HEAD 200。