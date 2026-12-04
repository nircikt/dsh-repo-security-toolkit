# fingerprintjs/botd

- 来源: https://github.com/fingerprintjs/botd
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/fingerprintjs/botd/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: 开源浏览器端 bot 检测库（MIT）。可检测无头浏览器（Chrome/Firefox）、Selenium、Playwright、PhantomJS、Nightmare、Electron、SlimerJS 等自动化工具；提供 CDN 与 NPM 两种集成方式；返回 bot/bot_type/bot_info 结构化结果。维护状态为 stability-only。
- 用法:
  - CDN: `import('https://openfpcdn.io/botd/v2').then(Botd=>Botd.load()).then(b=>b.detect()).then(console.log)`
  - NPM: `npm i @fingerprintjs/botd` 后 `import { load } from '@fingerprintjs/botd'; load().then(b=>b.detect())`
- 限制: 开源版仅覆盖基础 bot 检测，需 JavaScript 运行；高级能力（AI Agent/Assistant 检测、反检测浏览器识别、Web Bot Auth、服务端校验）属商业 Fingerprint Pro；路线图仅修关键缺陷，新功能少。
- 验证: README 含 CDN/NPM 双示例、能力对比表、API 结果样例与文档链接，内容完整。
- 验证状态: 文档/源码分析