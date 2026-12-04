# chentaymane/manyfaces

- 来源 URL: https://github.com/chentaymane/manyfaces
- 采集方式: web_fetch https://raw.githubusercontent.com/chentaymane/manyfaces/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 本地浏览器 profile 管理器（反检测多账号/测试环境隔离）；每 profile 独立存储/代理/设备设置；引擎 Camoufox(Firefox)/Chromium(Playwright)/Android 模拟器(scrcpy)；搜索/过滤/批量创建/克隆/随机化、代理池随机或轮询、cookie 导入导出、profile 导入导出、pywebview 桌面窗、FastAPI 面板与 `/docs`、Python 自动化入口。
- 用法要点: `pip install -r requirements.txt` → `python run.py`（`--no-open`；或 START.bat/start.sh；桌面 `python desktop.py`）；引擎 `python -m camoufox fetch` / `python -m playwright install chromium`；数据 `~/.antidetect/`（`ANTIDETECT_DATA_DIR` 可改）；打包 `pyinstaller build.spec`；自动化 `from antidetect.automate import launch`。
- 限制: Android profile 约 4-5GB/个且需虚拟化；Camoufox 需 0.5.9+；导出含代理凭据/cookie 属敏感；遵守目标站点规则。
- 验证状态: ok（README 抓取成功，HTTP 200）