# leogomezz4t/pytextnow_api

- 来源: https://github.com/leogomezz4t/pytextnow_api
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/leogomezz4t/pytextnow_api/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- TNAPI / PyTextNow：使用 TextNow 实现免费可编程短信的 Python 模块（**项目已停止维护**）。
- 发送 SMS/MMS（图片、视频）、获取新消息/全部消息/已发送消息、过滤消息、同步阻塞等待回复。
- `@client.on("message")` 事件处理器（装饰器）实现简单 bot。
- Message/MultiMediaMessage 类封装（内容、号码、日期、媒体下载等）。

## 用法
- 安装：`pip install PyTextNow`（或 git clone）。
- 认证：`pytextnow.Client("username", sid_cookie="sid", csrf_cookie="csrf")`，cookie 需从 TextNow 网页抓取（README 提供视频指引）。
- cookie 错误时 `client.auth_reset()` 重新提示。
- 发送：`client.send_sms("number", "Hello World!")`、`client.send_mms("number", file_path)`。
- 收消息：`client.get_unread_messages()`、`client.wait_for_response("number")`。

## 限制
- **THIS PROJECT IS NO LONGER BEING MAINTAINED**（README 首行声明）。
- 依赖 TextNow 网页接口与手动抓取的 cookie，接口变更即失效。
- 许可证：MIT。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
