# sexfrance/characterai-account-creator

- 来源: https://github.com/sexfrance/CharacterAI-Account-Creator
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: 批量自动创建 Character.AI 账号的工具。带邮箱验证、代理支持、多线程批量处理、自动用临时邮箱服务取验证链接、绕过 reCAPTCHA，账号结构化输出到文件。
- 用法: Python 3.7+；`python3 -m venv venv` → 激活 → `pip install -r requirements.txt`；代理放 `input/proxies.txt`，配置 `input/config.toml`；`python main.py`；输出 `output/accounts.txt`。
- 限制: README 声明仅供教育/研究，作者不对滥用（封号）负责；须合规用代理避免违反 ToS；代码质量自述粗糙。
- 验证: HTTP 200，README 含安装/特性/用法/免责声明。