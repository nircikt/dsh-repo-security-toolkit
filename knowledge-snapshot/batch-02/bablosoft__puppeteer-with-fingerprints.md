# bablosoft/puppeteer-with-fingerprints

- 来源 URL: https://github.com/bablosoft/puppeteer-with-fingerprints
- 采集方式: web_fetch https://raw.githubusercontent.com/bablosoft/puppeteer-with-fingerprints/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: puppeteer 指纹替换插件，通过 FingerprintSwitcher 服务获取真实设备指纹并替换浏览器属性（WebGL/canvas/字体/分辨率/navigator 等）；useFingerprint/useProxy/useProfile/useBrowserVersion；launch/spawn；createPlugin 多实例；指纹可存文件复用；TypeScript 声明完整。
- 用法要点: `npm i puppeteer-with-fingerprints`（+puppeteer 或 puppeteer-core）；`plugin.setServiceKey('')`（空=免费版）；`plugin.fetch({tags:['Microsoft Windows','Chrome']})` → `plugin.useFingerprint(fp)` → `plugin.launch()`；迁移仅需换 import + 调 useFingerprint/useProxy + plugin.launch。
- 限制: 仅 Windows（Linux/macOS 不可用）；仍 beta；必须用随包自带 Chrome（不可换引擎/版本路径）；并行启动被同步；workers 需各自独立工作目录；免费版标签/过滤器/PerfectCanvas 受限、有请求限流；首次运行需下载浏览器较慢。
- 验证状态: ok（README 抓取成功，HTTP 200）