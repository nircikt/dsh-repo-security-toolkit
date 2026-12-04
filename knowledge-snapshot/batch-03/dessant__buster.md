# dessant/buster

## 元数据
- **仓库**: dessant/buster
- **区间**: batch-03 第 95 个（84–125）
- **来源**: https://raw.githubusercontent.com/dessant/buster/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: GPLv3（Copyright 2018-2026 Armin Sebastian）

## 能力
- 浏览器扩展，通过语音识别完成 reCAPTCHA 音频挑战，解决难以通过的验证码。
- 在 reCAPTCHA 组件底部点击扩展按钮即开始解题；适用于因身体/认知能力、社会文化背景、设备或网络原因难以通过视觉验证码的用户。
- 目标：把自动化系统使用的解决方案带给普通用户，改善网页访问体验。
- 客户端应用（Client App）：模拟用户交互、提高扩展成功率；需按扩展选项指引下载安装（Windows/Linux/macOS），独立仓库 `dessant/buster-client`。
- 发布渠道：Chrome Web Store、Firefox Add-ons、Microsoft Edge Add-ons、Opera Add-ons。
- 支持方式：Patreon、PayPal、Bitcoin。

## 用法
1. 在对应浏览器商店安装 Buster 扩展。
2. 在需要通过 reCAPTCHA 的页面，点击 reCAPTCHA 组件底部的扩展按钮，等待语音挑战自动识别完成。
3. 按扩展选项页指引下载并安装配套 Client App（Windows/Linux/macOS）以提升成功率。

## 限制
- 仅针对 reCAPTCHA **音频**挑战，不处理图像/视觉挑战或其他验证码类型（如 hCaptcha、Cloudflare）。
- 需要语音挑战可用；部分站点/场景可能无音频选项或音频内容识别失败。
- Client App 需按平台单独安装，增加部署成本。
- GPLv3 许可；非商业性个人工具，无企业支持。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未安装扩展实测。
