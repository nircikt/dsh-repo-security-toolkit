# 0xjacky/nginx-ui

- 来源 URL: https://github.com/0xjacky/nginx-ui
- 采集方式: web_fetch https://raw.githubusercontent.com/0xjacky/nginx-ui/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 又一款 Nginx Web UI（Go+Vue，单可执行文件）。在线编辑 nginx 配置（自研块编辑器 NgxConfigEditor / Ace 编辑器 + LLM 补全）、服务器 CPU/内存/负载/磁盘监控、配置变更自动备份与版本对比恢复、集群管理镜像到多节点、加密配置导出、ChatGPT 助手（多模型含 Deepseek-R1 思维链）、MCP 接口供 AI agent 管理、Let's Encrypt 一键部署与自动续期、在线日志检索/流量看板/访客地图、插件系统、Web 终端、暗黑模式。
- 用法要点: 首次访问 `http://<ip>:<port>` 初始化；可执行文件 `nginx-ui -config app.ini`；systemd `systemctl start nginx-ui`；Docker `uozi/nginx-ui:latest`（映射 /etc/nginx、/etc/nginx-ui、docker.sock，80/443）；Linux 一键脚本 `bash -c "$(curl -L https://cloud.nginxui.com/install.sh)" @ install`（默认端口 9000）。遵循 Debian sites-available/sites-enabled 目录约定。
- 限制: 需遵循 Debian 风格 nginx 配置目录（非 Debian 需手改 nginx.conf）；Docker 首次需空 /etc/nginx 卷；AGPL-3.0；部分高级功能依赖插件/LLM。
- 验证状态: ok（README 完整抓取）