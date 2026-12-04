# mahdi-hasan-shuvo/temp-mail

- 来源: https://github.com/mahdi-hasan-shuvo/temp-mail
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 10. 批量注册 · 接码 / 临时邮箱

## 能力
tempmail-mailtm：Mail.tm 临时一次性邮箱服务的 Python 客户端库（PyPI 包 tempmail-mailtm）。零样板 API，5 行内创建账号并收信；动态域名解析（自动查活跃域名）；健壮异常（AuthenticationError/RateLimitError/APIError）；上下文管理器自动清理 HTTP 会话；PEP 561 类型标记；100% 兼容旧 meail.py。方法：get_domains / create_account / token / get_messages / get_message / delete_message / delete_account。用于自动化测试、QA 邮箱验证、bot 开发、隐私保护。

## 用法
- 安装: `pip install tempmail-mailtm`
- 示例:
```python
from mailtm import Mail
with Mail() as client:
    account = client.create_account()
    auth = client.token(account['address'], account['password'])
    for msg in client.get_messages(auth['token']):
        print(msg['from']['address'], msg['subject'])
```

## 限制
- 仅封装 Mail.tm 服务，依赖其可用性与保留策略。
- 路线图：异步客户端、内置轮询监听尚未实现。
- 临时邮箱可能被目标平台风控。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。