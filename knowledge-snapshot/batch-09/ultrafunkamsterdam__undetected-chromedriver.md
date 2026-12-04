# ultrafunkamsterdam/undetected-chromedriver

- 来源: https://github.com/ultrafunkamsterdam/undetected-chromedriver
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 优化的 Selenium ChromeDriver 补丁，自动下载并 patch driver 二进制，规避 Distill/Imperva/DataDome/Botprotect 等反爬。支持 Chrome/Brave/Chromium，Python 3.6+；`uc.Chrome()` 一行启动、`version_main` 指定版本、`user_data_dir` 指定 profile、`add_cdp_listener` 订阅 DevTools 事件、`click_safe()`、`children()`；Docker 镜像可 VNC/RDP。
- 用法: `pip install undetected-chromedriver`；`import undetected_chromedriver as uc; driver = uc.Chrome(); driver.get(url)`；版本不匹配用 `uc.Chrome(version_main=95)`。
- 限制: 不隐藏 IP（数据中心/低信誉 IP 难过）；headless 官方不支持（已打补丁但未完全保证）；作者限制 issue 区；已被 nodriver 取代。
- 验证: raw HEAD 200（正文较长，含安装/用法/CDP 示例）。