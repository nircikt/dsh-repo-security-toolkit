# daijro/camoufox

## 元数据
- **仓库**: daijro/camoufox
- **区间**: batch-03 第 85 个（84–125）
- **来源**: https://raw.githubusercontent.com/daijro/camoufox/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 浏览器补丁部分 MPL-2.0；camoufox 发布包装 MIT

## 能力
- 开源反检测浏览器，面向 Web 抓取与 AI Agent，基于定制 Firefox 构建。
- 每次启动从真实设备分布（fpgen，scrapfly/fingerprint-generator）抽取新鲜、内部一致的设备指纹，由 C++ 层回答 Web API（navigator、screen、WebGL、字体、音频、WebRTC），页面看到的是原生值而非 JS 覆盖。
- 指纹伪装：Canvas/WebGL 像素来自真实 OS/驱动/GPU；按身份选择 canvas 行为；GPU 名称与像素一致；软件渲染主机不宣称 GPU。
- 隐藏自动化：Playwright evaluate/选择器/init script 运行在页面看不到的隔离世界（Juggler）；`navigator.webdriver=false`；`fill`/`insert_text` 模拟真实粘贴；鼠标移动按帧合并为真实 125Hz 鼠标；滚轮按物理刻度；SOCKS5 带认证代理；无头模式报告桌面级指针。
- 每上下文独立身份：`NewContext(browser, os=..., proxy=...)`，per-context setter 在页面脚本运行前密封。
- 人因输入（humanize）：`humanize=True` 用 myuri 在驱动进程里生成拟人路径/按键/滚轮；每个通道（mouse/keyboard/scroll）可替换部分；支持 seed、速度设置。
- 自动化增强：主世界代码执行（`main_world_eval`）、动画即时结束、读取封闭 shadow root、多身份同浏览器。
- 附加组件：加载本地 addon、默认捆绑 uBlock Origin、禁止 addon 开新标签页、addon 运行于隐私模式。
- 启动器：`camoufox fetch` 安装/固定浏览器构建；`geoip=True` 从代理出口 IP 取时区/语言/地理位置/WebRTC IP；远程 Playwright 服务器；`pin_cpu_cores`；屏蔽图片/WebRTC/WebGL；`camoufox server`。
- Debloat：编译期去遥测、禁用 onboarding、关闭 Mozilla 后台服务，界面保持原生 Firefox。
- 构建：仓库提供 `browser/patches` + `browser/additions`，fetch Firefox → 应用补丁 → `make build/package`，支持 linux/windows/macos 交叉编译，Docker 构建。
- 泄漏调试流程：从原生 Firefox 逐步加入 Camoufox 变更定位检测点（make ff-dbg、config.patch、playwright 补丁逐项回归）。

## 用法
```bash
pip install -U "camoufox[geoip]"
camoufox fetch
```
```python
from camoufox.sync_api import Camoufox
with Camoufox(headless=True) as browser:
    page = browser.new_page()
    page.goto("https://example.com")
```
```python
import asyncio
from camoufox.async_api import AsyncCamoufox
async def main():
    async with AsyncCamoufox(headless=True, humanize=True) as browser:
        page = await browser.new_page()
        await page.goto("https://example.com")
asyncio.run(main())
```
```javascript
import { Camoufox } from "camoufox";
const browser = await Camoufox({ headless: true });
const page = await browser.newPage();
await page.goto("https://example.com");
```

## 限制
- 仍是 Firefox 指纹：部分 WAF 检测 SpiderMonkey 引擎行为，无法伪装成 Chromium。
- 指纹一致性要求高，可能被反检测厂商找到单一不匹配点；README 明确承认"仍可能被检测"，并提供检测上报模板。
- 驱动（Python/TypeScript launcher）在 `CamouBrowser/camoucore` 仓库开发，本仓库只构建浏览器；驱动 bug 需去 camoufcore 上报。
- 构建在 Linux 运行，WSL 不支持。
- 建议配合轮换代理（住宅 IP）使用。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
