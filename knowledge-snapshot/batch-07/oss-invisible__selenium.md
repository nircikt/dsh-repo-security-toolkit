# oss-invisible/selenium

- 来源: https://github.com/oss-invisible/selenium
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/oss-invisible/selenium/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: invisible_selenium——与 invisible_playwright 同引擎（C++ 源码级补丁反检测 Firefox），但暴露 Selenium API。无 geckodriver/Marionette（不置 navigator.webdriver），指纹在引擎内设定（navigator/屏幕/GPU/WebGL/canvas/字体/音频/WebRTC/时区/网络），真人鼠标轨迹、输入走真实路径。每会话随机指纹，可 seed 复现、pin 字段、代理、timezone 随出口 IP、headless 与 headed 同指纹、profile_dir 持久化。
- 用法: 装 uv，`uv add invisible-selenium`，`uv run invisible-selenium fetch`；`from invisible_selenium import webdriver; driver = webdriver.Firefox(seed=..., proxy=..., timezone=...)`；不要再装 selenium（本包已实现其 API）；CLI `invisible-selenium fetch|version`。
- 限制: Windows x64/ARM64(模拟)/Linux x64；反检测绕过违反目标站 ToS，仅供研究；MIT（引擎 MPL-2.0）。
- 验证: 文档/源码分析（仅采集 README，未安装）。