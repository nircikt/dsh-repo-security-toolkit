# joeyagreco/pythontextnow

- 来源: https://github.com/joeyagreco/pythontextnow
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/joeyagreco/pythontextnow/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- TextNow 的 Python 封装，可从 Python 发送 SMS 消息。
- 通过 `ConversationService` 在指定电话号码会话上执行操作：获取消息、发送消息、发送媒体（图片/视频/GIF）、标记已读、删除消息、删除会话。
- 提供客户端配置（用户名 + SID cookie）与从浏览器抓取 cookie 的指引。

## 用法
- 安装：`pip install pythontextnow`（Python >= 3.10）。
- 配置：`Client.set_client_config(username=..., sid_cookie=...)`。
- 使用：`ConversationService(conversation_phone_numbers=[...])`，号码需 E.164 格式。
- 示例：`conversation_service.get_messages()`（生成器）、`send_message(message=...)`、`send_media(file_path=...)`、`mark_as_read(...)`、`delete_message(...)`。

## 限制
- 许可证：MIT。
- 依赖有效的 TextNow 账号与 SID cookie，需自行从浏览器获取。
- 仅面向 TextNow 平台，不通用。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
