# f0ng/captcha-killer-modified

## 元数据
- **仓库**: f0ng/captcha-killer-modified
- **区间**: batch-03b 第 119 个（105–125）
- **来源**: https://raw.githubusercontent.com/f0ng/captcha-killer-modified/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:09+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- **适配新版 Burp Suite 的 captcha-killer 插件**（原项目 c0ny1/captcha-killer），用于 Burp 中对验证码做识别、替换、爆破。
- 插件优化点：
  1. 修复原项目 `sun.misc.BASE64Encoder` 报错问题。
  2. 优化 `data:image` 验证码识别。
  3. 集成 **ddddocr** 验证码识别库。
  4. 增加自定义关键词获取验证码。
- 识别能力：默认 ddddocr 模板，识别成功率约 85%；支持验证码位数截取、字符混淆替换（如 O/0）、多帧 gif 二次处理、URL 解码、base64 URLSafe 转义（- → +、_ → /）。
- 交互增强：
  - `@captcha-killer-modified@` 关键字：在需要验证码的请求字段中使用，同时携带 token 等校验字段。
  - `@captcha@` 参数：在 Repeater 参数内测试时替代验证码。
  - 自定义验证码模板、识别结果关键字显示、响应提取。
  - 算术验证码识别：服务端识别代码增加算术接口，可对复杂算术验证码自训模型（默认配置若依验证码，109 个测试 98%+ 准确率）。
- 维护活跃：更新日志从 2022 到 2024 持续修复（burp 版本兼容、base64 \n、token、gif 多帧、URL 解码、intruder 速度等）。
- 提 issue 需说明：Burp 版本、启动 Burp 的 JDK 版本、Extender Options 配置的 JDK 版本。

## 用法
- 在 Burp Extender 中加载插件 jar；开启插件按钮控制是否启用（避免拖慢 intruder）。
- 在需要验证码的请求参数中使用 `@captcha@`（Repeater 测试）或 `@captcha-killer-modified@`（携带 token 字段的登录包）。
- 配置识别模板与关键词；验证码位数不符时在识别代码中截取（如 `text=ocr.classification(img_bytes)[0:4]`），字符混淆可替换（如 `replace("0","O")`）。
- 复杂算术验证码可用 reg2/reg3 模板（reg3 需额外训练/捐赠）。
- 详细用法与常见报错见 FAQ.md。

## 限制
- 面向 Burp Suite 的验证码识别/爆破插件，不解决其他工具的验证码问题。
- 识别准确率约 85%（默认模板），复杂/新式验证码需自训模型或定制模板。
- 依赖 ddddocr 等识别库，识别耗时与服务器性能相关；intruder 大量请求时速度受限。
- 插件与 Burp 版本强耦合，新版 Burp 需等待适配版本（更新日志显示多次修复）。
- 未声明许可证；作者声明仅限安全自查检测，禁止擅自用于攻击或商业用途。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
