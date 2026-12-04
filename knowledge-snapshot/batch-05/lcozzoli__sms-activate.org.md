# lcozzoli/sms-activate.org

- 来源: https://github.com/lcozzoli/sms-activate.org
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/lcozzoli/sms-activate.org/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- sms-activate.org API 的完整 TypeScript 封装（npm 包 sms-activate-org），支持全部 API。
- 自动解析国家与服务名称，提供取号、等待验证码、上报成功/失败等流程化 API。

## 用法
- 安装：`npm install sms-activate-org`。
- 使用：
  - `const api = new SMSActivate('myapikey')`（或 .env 中 `SMS_ACTIVATE_API_KEY`）。
  - 查余额：`api.getBalance()`。
  - 取号：`api.getNumber({ service: 'Gmail', country: 'France' })` → 拿到 `number.phoneNumber`。
  - 等码：`number.getCode(180)` 取验证码，`number.success()` / `number.failed()` 上报结果。

## 限制
- 依赖 sms-activate.org 平台账号与 API key（付费接码服务）。
- 号码可用性与到码率取决于平台与目标服务风控。
- 许可证未在 README 明确标注。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
