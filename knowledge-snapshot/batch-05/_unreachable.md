# batch-05 不可访问仓库汇总（_unreachable）

采集时间：2026-12-04
区间：unique_repos 168-209（含 168，不含 210）

以下仓库在采集链（raw HEAD README → GitHub API readme → main/master README）中均无法获取 README，标记为「不可访问或采集失败」。按任务要求汇总于本文件，另为每个仓库保留独立卡片以便追溯。

## lainsnl/outlookregister
- 来源: https://github.com/lainsnl/outlookregister
- 采集结果：
  - raw HEAD README.md → HTTP 404
  - main/README.md、master/README.md → HTTP 404
  - GitHub API `repos/lainsnl/outlookregister/readme` → HTTP 403（`API rate limit exceeded for 125.112.216.29`）
- 独立卡片：lainsnl__outlookregister.md
- 验证状态：不可访问或采集失败

## lauriewired/jadxexecute
- 来源: https://github.com/lauriewired/jadxexecute
- 采集结果：
  - raw HEAD README.md → HTTP 404
  - main/README.md、master/README.md → HTTP 404
  - GitHub API `repos/lauriewired/jadxexecute/readme` → HTTP 403（rate limit exceeded）
- 独立卡片：lauriewired__jadxexecute.md
- 验证状态：不可访问或采集失败

## lazy-luo/smargate
- 来源: https://github.com/lazy-luo/smargate
- 采集结果：
  - raw HEAD README.md → HTTP 404
  - main/README.md、master/README.md → HTTP 404
  - GitHub API `repos/lazy-luo/smargate/readme` → HTTP 403（rate limit exceeded）
- 独立卡片：lazy-luo__smargate.md
- 验证状态：不可访问或采集失败

## 说明
- 三个仓库的 raw.githubusercontent.com 在 HEAD/main/master 分支均返回 404，GitHub API 匿名请求触发 rate limit（403）导致无法用 API readme 兜底。
- 卡片仅记录采集失败事实，不虚构能力/用法；命名推断内容已明确标注为「未经验证」。
- 未安装、未运行、未改动 README/repos.json。
