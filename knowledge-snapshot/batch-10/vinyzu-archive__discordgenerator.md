# 知识卡片：vinyzu-archive/discordgenerator

- 来源：https://raw.githubusercontent.com/vinyzu-archive/discordgenerator/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
DISLOCK v2.3，号称最先进的 Discord 浏览器令牌生成器（Browser Generator），用 AI 生成 Unlocked Token，靠 Human Emulation 绕过 Discord 检测。功能：discord.com 与 discord.com/register 的 Token Generator、hcaptcha.com 的 Captcha Tester。基于作者自写的 Botright 浏览器自动化库。仓库已被归档到 vinyzu-archive 且 README 标注「TEMPORARY INACTIVE and NOT WORKING」。

## 用法要点
- 安装（Python）：`git clone` → `cd` → `pip install -r requirements.txt` → `playwright install` → `python main.py`。
- 模式：`Token Generator`（经典方式，有时锁）、`Unclaimed Generator`（多数解锁）、`Captcha Tester`（测 CaptchaAI）。
- 需要 HQ Proxies/IPs 才能拿到未锁令牌；可用轮换 IP 重启路由器替代。
- 仅 Windows + Git + Pip。

## 限制
- 许可证 GNU GPL-3.0（商用允许但须公开源码/许可/版权）。
- README 明确标注项目暂停、当前不工作；依赖付费高质量代理。
- 仅面向本人授权的测试环境。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机安装/运行（shell 不可用）。