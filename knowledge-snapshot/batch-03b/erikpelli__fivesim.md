# erikpelli/fivesim

## 元数据
- **仓库**: erikpelli/fivesim
- **区间**: batch-03b 第 117 个（105–125）
- **来源**: https://raw.githubusercontent.com/erikpelli/fivesim/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:08+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明（仓库自带 LICENSE，erikpelli 为 GoProxy 维护者）

## 能力
- **fivesim**：5SIM（5sim.net）接码平台 API 的 **Python 客户端库**，目前最全的 FiveSim API 封装，尽量把响应映射为 Python 对象。
- 非官方库，与 5sim.net 网站无直接关联；目标是让应用无需处理所有响应分支即可使用 5SIM API。
- 5SIM 服务能力（README 介绍）：
  - 24/7 在线接短信，全自动，验证码即时到达。
  - 来自选定站点/应用的无限量消息接收；单号成本从 0.014 美元起，无月租。
  - 覆盖 180+ 国家虚拟号码，支持多国注册。
  - 多种充值方式（Visa/MasterCard/MIR、Alipay、Apple Pay、Google Play、Samsung Pay 等）。
  - 通过 API 自动注册账号。
- 账号评级系统：初始 96 分，最高 96 分；充值 +8、按时完成订单 +0.5/+0.4、取消/封禁 -0.1、超时 -0.15；归零后 24 小时内无法下单，之后恢复初始值。

## 用法
- 安装：`pip install fivesim`。
- 基本用法：
  ```python
  from fivesim import FiveSim, Country, Operator, FiveSimError
  client = FiveSim(api_key="YOUR_5SIM_API_KEY")
  result = client.user.buy_number(country=Country.ARMENIA, operator=Operator.ANY_OPERATOR, product=ActivationProduct.EBAY)
  code = result.sms[0].activation_code
  ```
- 异常统一走 FiveSimError。

## 限制
- 非官方库，5SIM API 变更可能导致封装失效。
- 依赖付费接码服务：余额、号段、国家覆盖、接码成功率均受平台限制。
- 评级系统对超时/取消敏感，批量操作需控制节奏。
- README 只给一个买号示例，取消、余额、查询等 API 需读源码/GoDoc。
- 未声明许可证；用于自动化注册的合规性由使用者自行判断。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
