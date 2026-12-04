# filifun/heygen-auto-register

## 元数据
- **仓库**: filifun/heygen-auto-register
- **区间**: batch-03b 第 125 个（105–125）
- **来源**: https://raw.githubusercontent.com/filifun/heygen-auto-register/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:10+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- **HeyGen 网站自动注册脚本**：使用 Playwright 驱动 Chromium，模拟人的行为完成 heygen.com 注册流程。
- 两个入口：`email_service`（邮件内容获取服务，接收验证邮件）+ `register.py`（本地启动自动化注册）。
- 人机验证处理（可选）：对接 yescaptcha 第三方打码平台（充值积分，新注册客服送 1500 点），在 `extensions/yescaptcha/config.js` 填 ClientKey，或在 `app/.env` 配 KEY。
- 依赖：Chrome 浏览器 + requirements 中的 Python 依赖库。
- README 附项目演示视频。

## 用法
- 启动邮件内容获取服务：`python email_service`。
- 本地启动自动化注册：`python register.py`。
- 需要过 Google 人机验证时：注册 yescaptcha 充值，把 `app/env.example` 改名 `.env` 填 KEY，`extensions/yescaptcha/config.js` 的 clientKey 改成自己的。
- 依赖安装：按 requirements 装库，本机需 Chrome。

## 限制
- 强依赖第三方打码服务 yescaptcha（可选但实际注册大概率需要），充值额度决定成功率与规模。
- 注册流程随 heygen 网站改版可能失效，需要维护选择器与流程。
- README 极简，无参数说明、错误处理与代理/IP 池指引；风控应对需自行补充。
- 未声明许可证；作者声明仅供学习参考，批量注册账号的合规性由使用者自行判断。
- 无测试与文档保障，维护依赖作者更新。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
