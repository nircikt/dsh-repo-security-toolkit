# lauriewired/jadxexecute（不可访问）

- 来源: https://github.com/lauriewired/jadxexecute
- 采集方式: raw HEAD README.md → HTTP 404；main/master README.md → HTTP 404；GitHub API readme → HTTP 403（rate limit exceeded for public IP）
- 采集时间: 2026-12-04
- 验证状态: 不可访问或采集失败

## 能力
- 未能获取 README，能力未知。按命名与作者（LaurieWired，ghidramcp 作者）推断为 JADX 相关的 LLM/执行辅助工具（推断仅基于命名，未经验证）。

## 用法
- 未知（README 未获取到）。

## 限制
- raw.githubusercontent.com 的 HEAD/main/master README 均返回 404；GitHub API 匿名请求触发 rate limit（403），无法通过 API readme 兜底。
- 卡片仅记录采集失败事实，不虚构内容。

## 验证
- 多路径采集均失败，验证状态记为「不可访问或采集失败」。
