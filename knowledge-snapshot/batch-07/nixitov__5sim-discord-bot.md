# nixitov/5sim-discord-bot

- 来源: https://github.com/nixitov/5sim-discord-bot
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nixitov/5sim-discord-bot/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:48+08:00
- 能力: Discord 机器人，通过 5sim API 购买手机号（用于 Discord 手机验证）。命令：!bal 余额、!prices Discord 号码价格、!purchase (country) 购买（推荐 England/Netherlands）、!cancel (id) 取消订单、!ban (id) 封禁被 Discord 拉黑的号码。
- 用法: `pip install -r requirements.txt`；`py main.py` 生成 config.ini；在 Discord 开发者门户取 bot token、在 5sim.net 取 api key 填入 config.ini；邀请 bot 后使用命令。
- 限制: 接码/批量账号，违反 Discord/5sim ToS，仅供研究；需 5sim 账号余额与 Discord bot token。
- 验证: 文档/源码分析（仅采集 README，未运行）。