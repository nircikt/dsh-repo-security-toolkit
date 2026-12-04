# berstend/puppeteer-extra

- 来源 URL: https://github.com/berstend/puppeteer-extra
- 采集方式: web_fetch https://raw.githubusercontent.com/berstend/puppeteer-extra/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: puppeteer 的模块化插件框架（monorepo，Lerna + yarn workspaces）；官方主文档在 packages/puppeteer-extra；含 stealth（反检测）、recaptcha、adblocker 等插件；新增 playwright-extra 支持 Playwright；插件 API 干净（PuppeteerExtraPlugin 基类）。
- 用法要点: monorepo 开发 `yarn` → `yarn bootstrap` → `yarn build`；测试 `yarn test`（ava）；文档 `yarn docs`；发布 `yarn lerna publish`；最小插件示例 packages/puppeteer-extra-plugin-anonymize-ua。
- 限制: 主 README 仅为 monorepo 入口，实际用法需看 packages/puppeteer-extra 子包文档；puppeteer 版本保持宽松 devDependency。
- 验证状态: ok（README 抓取成功，HTTP 200）