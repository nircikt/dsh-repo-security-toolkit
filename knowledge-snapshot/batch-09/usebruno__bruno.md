# usebruno/bruno

- 来源: https://github.com/usebruno/bruno
- 采集方式: raw HEAD/main/master README.md 均 404（文件名为小写 readme.md）→ api readme (HTTP 200, base64)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 开源 API 探索与测试 IDE（Postman/Insomnia 替代）。集合以 OpenCollection YAML 直接存本地文件夹；原生 Git/版本控制协作；完全离线（无云同步）；跨平台（mac/win/linux）；Bruno CLI（`@usebruno/cli`，`bru run`）适合自动化测试与 CI/CD，官方 Docker 镜像 `usebruno/cli`；可从 Postman 导入；MIT。
- 用法: 官网下载二进制或 brew install bruno / choco install bruno / scoop / snap / flatpak / apt / winget；CLI `npm install -g @usebruno/cli` 后 `bru run`/`bru run request.yml`/`bru run folder --env Local`；Docker `docker run -v $(pwd):/bruno usebruno/cli run`。
- 限制: MIT（付费版有额外商业功能）；离线优先无云同步；高级特性在商业版。
- 验证: raw 各分支 README.md 404（实际文件名 readme.md 小写），api readme 200 解出 base64。