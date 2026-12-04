# lonelam/subconverter-rs

- 来源: https://github.com/lonelam/subconverter-rs
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
用 Rust 重写的代理订阅转换工具（源自 C++ 版 subconverter），性能与可靠性提升，兼容原配置。支持多协议：AnyTLS、VLESS、Hysteria2、VMess、Trojan、SS、SSR、HTTP/SOCKS、WireGuard、Snell、SSD 等，目标格式含 Clash、SingBox、Surge、V2Ray、Quantumult(X)、Loon、Surfboard、Mellow、SIP002/8、Mixed。提供节点过滤/重命名/emoji、模板与规则集、HTTP RESTful API。可 WASM 一键部署 Netlify。

## 用法
- API: `http://127.0.0.1:25500/sub?target=%TARGET%&url=%URL%&config=%CONFIG%`
- Docker: `docker run -d -p 25500:25500 lonelam/subconverter-rs`
- Crates.io: `cargo install subconverter`
- 源码: `cargo build --release --features=web-api`
- 本地生成: `generate.ini` + `subconverter -g`
- 快捷: `/surge2clash?link=...`

## 限制
- README 标注 BETA，核心功能已实现但可能有粗糙边角。
- 部分协议/目标组合为部分支持或未测试（矩阵中标 ⚠️/⬇️/❌）。
- 公共 demo 部署有隐私风险，测试勿传敏感订阅。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL-3.0+。