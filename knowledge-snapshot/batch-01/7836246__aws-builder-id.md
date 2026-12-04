# 7836246/aws-builder-id

- 来源 URL: https://github.com/7836246/aws-builder-id
- 采集方式: web_fetch https://raw.githubusercontent.com/7836246/aws-builder-id/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: AWS Builder ID 自动注册工具（Python 3.10+ + Selenium + undetected-chromedriver）。多地区环境模拟（美国/德国/日本语言与时区）、桌面/移动 User-Agent 切换、指纹随机化（CPU 核数/内存/WebGL）、静态与动态代理 API、临时邮箱自动收码（推荐 cloudflare_temp_email，支持 Outlook IMAP）、反检测绕过自动化检测。成功账号存 accounts.jsonl。
- 用法要点: `git clone` → `pip install -r requirements.txt` → 部署 cloudflare_temp_email 并配置 Email Routing → 编辑 config/config.yaml（worker_url/domain/region/device_type/proxy）→ `python src/runners/main.py`（Windows 用 run.bat）。辅助脚本 switch_region.py / switch_device.py / check_proxy.py / check_fingerprint.py。
- 限制: 依赖外部临时邮箱服务与 Chrome；需自行配置代理；仅供学习研究，需遵守 AWS 服务条款；被检测时需换代理/移动模式/地区。
- 验证状态: ok（README 完整抓取）