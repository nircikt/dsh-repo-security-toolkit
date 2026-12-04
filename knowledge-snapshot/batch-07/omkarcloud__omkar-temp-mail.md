# omkarcloud/omkar-temp-mail

- 来源: https://github.com/omkarcloud/omkar-temp-mail
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/omkarcloud/omkar-temp-mail/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:50+08:00
- 能力: Python 临时邮箱库，基于 1secmail 等域名生成一次性邮箱并读取最新邮件。方法：get_domains() 列可用域名、get_email_link(email) 取最新邮件首个链接、get_body(email) 取正文、deleteMailbox(email) 删邮箱、get_email_link_and_delete_mailbox(email) 取链接并删邮箱。
- 用法: `python -m pip install omkar-temp-mail`；`from omkar_temp_mail import TempMail; TempMail.get_domains()` / `TempMail.get_body(email)`。
- 限制: 依赖第三方临时邮箱服务可用性；一次性邮箱仅用于测试/注册验证，勿用于重要账户。
- 验证: 文档/源码分析（仅采集 README，未安装）。