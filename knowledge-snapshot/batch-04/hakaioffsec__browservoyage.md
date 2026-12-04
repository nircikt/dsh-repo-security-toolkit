# hakaioffsec/browservoyage

- 来源: https://github.com/hakaioffsec/browservoyage
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hakaioffsec/browservoyage/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:21+08:00
- 能力: BrowserVoyage —— 从主流浏览器提取 cookies 和密码的命令行工具与 Rust 库（GPLv3）。跨平台（Windows/macOS/Linux）、模块化。支持 Chrome、Firefox、Edge、Safari(仅 macOS)、Brave、Chromium。
- 用法:
  - 构建: `git clone ... && cargo build --release`，产物 `./target/release/browservoyage`
  - 全部导出: `./target/release/browservoyage`（输出到 browser_data_export/）
  - 指定: `browservoyage --browsers chrome,firefox --content credentials --format csv --output passwords.csv`
  - 库: Cargo.toml 加 `browservoyage = { git = "..." }`，调用 `extract_browser_data(&ExtractionConfig::default())`
- 限制: 提取浏览器凭据属敏感操作，仅限自有/授权测试环境；GPLv3；Safari 仅 macOS。
- 验证: README 含支持浏览器、安装、Quick Start、库用法、许可，内容完整。
- 验证状态: 文档/源码分析