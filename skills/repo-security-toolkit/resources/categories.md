# 分类索引

| 分类 | 覆盖内容 | 典型仓库 |
|---|---|---|
| 1. 逆向工程工具链与合集 | 静态/动态/移动/反调试 | Ghidra, radare2, jadx, Apktool, Frida, unidbg |
| 2. 脱壳/反混淆/静态分析 | 脱壳、反混淆、加密常量识别 | NP-Manager, hrtng, findcrypt-yara, HexRaysPyTools |
| 3. 动态插桩与 Hook | Frida, QBDI, LSPosed, Magisk | frida, frida-gum, QBDI, LSPosed, LSPatch |
| 4. 移动端逆向 | APK/IPA/小程序/Unity | jadx, Apktool, dex2jar, objection, Il2CppDumper |
| 5. 抓包与流量改写 | mitmproxy, whistle, ProxyPin, Burp | mitmproxy, whistle, ProxyPin, lightproxy, Galaxy |
| 6. 破解/Keygen/授权/补丁 | 授权研究、PE/ELF 补丁 | keygen-api, SigFlip, petool, patchelf |
| 7. 反向代理/API 中转/隧道 | LLM 网关、通用反代、隧道、订阅 | one-api, new-api, sub2api, frp, subconverter |
| 8. 批量注册·自动化基座 | Playwright/Selenium/CDP | patchright, nodriver, botasaurus, SeleniumBase |
| 9. 批量注册·反检测/指纹 | 指纹浏览器、反检测 | camoufox, ShardBrowser, CloakBrowser, ManyFaces |
| 10. 批量注册·接码/临时邮箱 | SMS、OTP、临时邮箱 | httpsms, textbee, NortixMail, otpkit |
| 11. 批量注册·验证码 | OCR、Turnstile、hCaptcha | ddddocr, nopecha, Turnstile-Solver, cfsolve |
| 12. 批量注册·站点专用注册机 | 协议/浏览器注册机 | any-auto-register, outlook-auto-register, grok-register |
| 13. 代理池/IP 轮换 | 代理池、IP 轮换 | proxy_pool, Resin, mubeng, requests-ip-rotator |
| 14. 拼装流水线 | 逆向/抓包/反代/注册组合 | 见 workflows.md |

> 完整仓库到分类的映射见 `repo-hunt/state/repos.json` 的 `category_rows`。