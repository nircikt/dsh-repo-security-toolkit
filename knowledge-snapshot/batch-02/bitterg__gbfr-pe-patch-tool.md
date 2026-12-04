# bitterg/gbfr-pe-patch-tool

- 来源 URL: https://github.com/bitterg/gbfr-pe-patch-tool
- 采集方式: web_fetch https://raw.githubusercontent.com/bitterg/gbfr-pe-patch-tool/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 针对《碧蓝幻想：Relink》的 Windows 存档/运行时修改工具（Wails+Go+Vue）；因子/祝福/召唤石/配装编辑、AOB 内存扫描、运行时注入 patch_core.dll（怪物多倍血/受伤倍率/昏厥/Overdrive/OD 变化率）、自动聊天（注入 sendMessage，HTTP 接口 127.0.0.1:17395）、货币/坐标/飞行、团队伤害悬浮窗、零帧开箱、巴武掉落 100% 等。
- 用法要点: 先备份存档（默认 `C:\Users\<用户名>\AppData\Local\GBFR\Saved\SaveGames\`）；运行 `build-windows.bat` 构建（需 Go1.23+/Bun 或 npm/Wails v2/VS BuildTools）；运行时功能需游戏运行中并连接进程，重启游戏需重新应用；支持 English/简体中文切换。
- 限制: 仅 Windows amd64；游戏大版本更新后 AOB 可能失效；多人联机可能影响他人；仅供学习研究。
- 验证状态: ok（README 抓取成功，HTTP 200）