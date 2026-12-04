# 不可访问仓库记录

- 采集时间：2026-12-04T08:00:00+08:00
- 采集方式：web_fetch GitHub API readme 端点

| 仓库 | 状态 | 说明 |
|---|---|---|
| 4ra1n/agent-sec-toolkit | 404 | 仓库不存在或已改名 |
| 0xdea/r2frida | 404 | 仓库不存在或已改名（可能并入 frida-scripts） |
| 0xdea/tiny_tracer | 404 | 仓库不存在或已改名 |
| 0xdea/hollows_hunter | 404 | 仓库不存在或已改名 |

> 这些仓库在 README 清单中列出，但当前 GitHub API 返回 404，无法采集 README。后续可尝试 raw 端点或仓库主页确认是否迁移。