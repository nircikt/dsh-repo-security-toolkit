# maoleio/cpa-codex-manager

- 来源: https://github.com/maoleio/cpa-codex-manager
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 12. 批量注册 · 站点专用注册机（协议级 / 浏览器级）

## 能力
专为 OpenAI 账号池设计的高性能管理面板，集成全自动批量注册、CLIProxyAPI 平台账号池实时监控与智能维护。多模式并发注册：并行模式（最高 50 线程、1000 条任务）、流水线模式（随机启动间隔模拟真实用户规避风控）。CLIProxyAPI 账号自动巡检：401 认证失效检测、Quota 额度耗尽检测，自动物理删除异常账号。智能自动补货：实时号池监控、低于阈值自动触发补货、补货任务首页展示、详细补货日志。全栈监控面板：WebSocket 逐行日志流、进度可视化。多邮箱生态：Outlook、TempMail、CloudMail。紧急防御与熔断：动态阈值保护（就绪账号低于设定值自动随机清理半量）、自定义冷却重试、异常账号全自动清理。集成 CLIProxyAPI 管理。

## 用法
- 环境: Python 3.10+；`uv sync` 或 `pip install -r requirements.txt`
- 运行: `cp .env.example .env` → `python webui.py` → http://localhost:8000，系统设置页添加 CPA 服务
- Docker: 拉取 docker-compose.yml（`curl -O .../docker-compose.yml`），`docker compose up -d`，端口 8000
- 桌面: `pip install pywebview && python desktop.py`（本地 SQLite，仅 127.0.0.1）
- 打包: `scripts/build_macos_dmg.sh`（macOS）/ `scripts\build_windows.bat`（Windows）

## 限制
- 仅供学习、研究、技术交流，需遵守 OpenAI 服务条款，后果自负。
- 依赖 CLIProxyAPI 作为账号池后端。
- 建议巡检频率 60 分钟一次；补货推荐并行模式。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。v1.1.0 起注册主流程升级为新状态机会话链路。