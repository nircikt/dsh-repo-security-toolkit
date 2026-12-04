# sazumivicky/cursor-reset-tools

- 来源: https://github.com/sazumivicky/cursor-reset-tools
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:51+08:00
- 能力: 重置 Cursor IDE 机器 ID 的 Web 工具（Node/Express + EJS）。重置 Machine ID 绕过“本机试用账号过多”、清除用量缓存、阻止自动更新、解锁 Pro 试用特性、绕过 token 限额；跨 Windows/macOS/Linux；展示系统与 Cursor 安装信息。
- 用法: `git clone` → `npm install` → `npm start`（需管理员：`sudo npm start`）→ `http://localhost:3000`；修改 `%APPDATA%\Cursor\machineId` / `~/Library/Application Support/Cursor/machineId` / `~/.config/cursor/machineid`。
- 限制: MIT；README 声明仅供教育/研究，风险自负；需管理员权限改系统文件；属绕过 Cursor 限制的灰色工具。
- 验证: HTTP 200，README 含特性、安装、原理与免责声明。