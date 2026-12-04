# bin-huang/camoufox-cli

- 来源 URL: https://github.com/bin-huang/camoufox-cli
- 采集方式: web_fetch https://raw.githubusercontent.com/bin-huang/camoufox-cli/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 基于 Camoufox（daijro/camoufox）的反检测浏览器 CLI + AI Agent Skills；C++ 层指纹伪造（canvas/WebGL/audio/屏幕指标/字体）、--persistent 持久身份（指纹/OS/locale 冻结）、无障碍树快照 + @ref 定位、会话隔离与 cookie 导入导出、命名 tab 并发、纯 shell 命令无代码生成。
- 用法要点: `npm install -g camoufox-cli`（Node>=20.10）或 `pipx install camoufox-cli`；`camoufox-cli install` 下载浏览器（Linux `--with-deps`）；`camoufox-cli open <url>` / `snapshot -i` / `click @e1` / `fill @e3 "q"` / `screenshot` / `close`；`--session`/`--tab`/`--proxy`/`--persistent`/`--locale`；`camoufox-cli skill` 打印用法；配置 `~/.camoufox-cli/config.json`；`npx skills add Bin-Huang/camoufox-cli`。
- 限制: 仅指纹层，IP 信誉/请求速率/行为检测仍有效（需配 --proxy 与合理节流）；匿名 GitHub API 限流时安装器回退抓 release 页；tab 名需各 agent 唯一（无强制）。
- 验证状态: ok（README 抓取成功，HTTP 200）