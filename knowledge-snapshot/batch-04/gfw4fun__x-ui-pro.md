# gfw4fun/x-ui-pro

- 来源: https://github.com/gfw4fun/x-ui-pro
- 采集方式: api readme (https://api.github.com/repos/gfw4fun/x-ui-pro/readme) — HTTP 200（raw HEAD/README.md 与 main/master 均 404，因文件名小写 readme.md，回退 API 获取 base64 内容）
- 采集时间: 2026-12-04T07:20+08:00
- 能力: 开源项目，为轻量安全的 Web 代理服务器提供自动安装脚本。融合 x-ui、v2rayA、warp、phishinitor 与 nginx，提供较完整方案（多协议/工具）绕过网络限制。经 nginx 处理 WebSocket/GRPC/HTTPUpgrade；支持多用户、端口 443 配置；单机/面板安装多域名；自动 SSL 续签、每日备份 x-ui.db 到 /var/backups；X-UI Xray/V2rayA 管理面板；兼容 Cloudflare CDN/IP；随机 170 套 HTML 模板；Tor/Phishin 国家切换；仅 Linux。
- 用法:
  - 安装 X-UI-PRO + ArgoSBS(单Box): `sudo su -c "$(command -v apt||echo dnf) -y install wget;bash <(wget -qO- raw.githubusercontent.com/GFW4Fun/x-ui-pro/master/x-ui-pro.sh) -panel 1 xuiver 2.9.3 -cdn off -secure no -country xx"`
  - 参数: `-panel 0-Ali.../1-MHSanaei/2-F.../3-Aghay...`、`-xuiver latest`、`--country ru,cn,de,fi,us`、`--secure yes`（需 GFW AntiDPI UA Random Patcher / GFW-knocker/MasahNG）、`-cdn on`、`-ufw on`、`-WarpcfonCountry XX -WarpcLicKey xxx`、`-CleanKeyCfon yes`、`-RandomTemplate yes`、`-Uninstall yes`
  - 卸载 V2rayA: `sudo sh -c "$(wget -qO- https://github.com/v2rayA/v2rayA-installer/raw/main/uninstaller.sh)"`
- 限制: 仅 Linux 服务器；安全模式需客户端侧 GFW AntiDPI UA Random Patcher / MasahNG；部分国家限制连接；`-country xx` 全允许；建议 443 + TLS。
- 验证: 内容经 API base64 解码为完整 markdown（安装/参数/配置截图/工具链接），自洽。
- 验证状态: 文档/源码分析