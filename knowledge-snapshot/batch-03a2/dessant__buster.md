# dessant/buster

- 来源: https://github.com/dessant/buster
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: Buster —— 面向浏览器的 CAPTCHA 求解扩展，通过语音识别自动完成 reCAPTCHA 音频挑战；提供 Chrome/Firefox/Edge/Opera 四个商店版本，并配套客户端应用（Windows/Linux/macOS）模拟用户交互以提高通过率。GPL v3。
- 用法: 从对应浏览器商店安装扩展；按扩展选项指引下载并安装客户端应用（或从 dessant/buster-client 获取），在 reCAPTCHA 组件底部点击扩展按钮即可求解音频挑战。
- 限制: 仅针对 reCAPTCHA 音频挑战，不处理图像/视觉类验证码；最佳成功率依赖客户端应用；结果受语音识别引擎与音频质量影响。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “Buster: Captcha Solver for Humans” 与 GPL v3 许可声明。
