# alibaba/lightproxy

- 来源 URL: https://github.com/alibaba/lightproxy
- 采集方式: web_fetch https://raw.githubusercontent.com/alibaba/lightproxy/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 基于 whistle 的开源抓包/代理工具（macOS & Windows，Electron）。开箱即用、全自动证书安装与系统代理设置；内置强大的 hosts/proxy/capture；可用 Node.js 编写代理规则（Hackable）。
- 用法要点: 下载 macOS dmg / Windows exe；快速上手 https://lightproxy.org/doc/getting-started；开发：`git clone` → `yarn run install-deps` → `yarn run dev`（需 nodejs>12，打包需 `npm install -g electron-builder`）。
- 限制: 仅 macOS/Windows 桌面；核心能力依赖 whistle；README 以介绍/下载/贡献为主，细节在官网文档。
- 验证状态: ok（README 完整抓取）