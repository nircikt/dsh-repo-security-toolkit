# emonahmmed/telegram-bulk-account-creator

## 元数据
- **仓库**: emonahmmed/telegram-bulk-account-creator
- **区间**: batch-03b 第 113 个（105–125）
- **来源**: https://raw.githubusercontent.com/emonahmmed/telegram-bulk-account-creator/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- **Telegram 批量账号创建工具**：通过 5sim.net 的接收短信 API 自动化批量注册 Telegram 账号与 session。
- 对接第三方短信接收服务（5sim.net），自动完成注册流程中的短信验证环节，无需自备手机号。
- README 附演示截图（注册流程截图），感谢 @NDev。

## 用法
- 配置 5sim.net API 密钥后运行工具，即可批量创建 Telegram 账号与 session。
- 使用依赖 5sim.net 短信接收 API，按服务条款与额度使用。

## 限制
- 强依赖第三方付费服务 5sim.net：余额、国家/号段可用性、接码成功率直接决定批量效果。
- 批量注册行为可能触发 Telegram 的风控（号码/设备/IP 限制、账号封禁），README 未说明风控对策。
- README 内容极简，无详细安装、参数与错误处理说明，需要读源码推断用法。
- 未声明许可证；自动化批量注册账号的合规性由使用者自行判断。
- 无测试、无文档保障，仅面向个人批量需求，不适合大规模运营。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
