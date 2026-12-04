# chris124567/cfsolve

- 来源 URL: https://github.com/chris124567/cfsolve
- 采集方式: web_fetch https://raw.githubusercontent.com/chris124567/cfsolve/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Rust 库 + CLI，无 headless 浏览器解 Cloudflare Turnstile 组件与挑战页；widget 返回 Turnstile token，challenge 页返回 `cf_clearance` cookie；浏览器 profile 文件（内置 profiles/safari-26-ios.json，仅 Safari/Chrome(ium) 类型）、capture-proxy 录制解码 payload 辅助生成 profile、支持 --sitekey/--action/--cdata/--blank-page/--proxy、库 API（Browser/Turnstile/Options/Outcome）。
- 用法要点: 需 rust-toolchain.toml 指定 Rust + CMake + C/C++ 编译器 + libclang + Git（构建 BoringSSL）；`cargo build --release --bin challenge`；`./target/release/challenge --page <url> /tmp/solve --solve --fingerprint profiles/safari-26-ios.json [--sitekey ...]`；库用 path 依赖并复制 `[patch]`（btls-sys/wreq/http2）；cf_clearance 必须同 IP+UA 使用。
- 限制: 仅 Safari/Chrome(ium) profile；profile 制作需手工/AI 辅助；新挑战构建或改版可能 `Error::Unsupported`；作者 2026-11-07 起不再维护、鼓励 fork；MIT（vendor 保留各自许可）。
- 验证状态: ok（README 抓取成功，HTTP 200）