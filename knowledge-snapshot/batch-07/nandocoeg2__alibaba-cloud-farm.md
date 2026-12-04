# nandocoeg2/alibaba-cloud-farm

- 来源: https://github.com/nandocoeg2/alibaba-cloud-farm
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nandocoeg2/alibaba-cloud-farm/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 批量注册阿里云账号并收割 Model Studio（百炼）API Key（每号 1M 免费 Qwen token）。用 Camoufox（Firefox 反检测）自动化，Cloudflare catch-all 域名→Gmail 的 IMAP OTP 收码，注册后 session 直通 Model Studio 无需再登录，自动跳过 Baxia 滑块验证码，从弹窗提取 `sk-ws-...` key。
- 用法: `pip install -r requirements.txt`；`camoufox fetch`（约 700MB）；`sudo chmod 666 /dev/uinput`（滑块求解可选）；改 farm.py 的 GMAIL_USER/GMAIL_APP_PW/EMAIL_DOMAIN；`xvfb-run -a python3 farm.py`；结果存 results.json；key 用于 `https://ws-xxxxx.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1/chat/completions`。
- 限制: 薅免费额度/批量注册，违反阿里云 ToS，仅供研究；数据中心 IP 约 50% 出滑块；无代理直连 VPS 可用。
- 验证: 文档/源码分析（仅采集 README，未运行）。