# bishopfox/bfdecrypt

- 来源 URL: https://github.com/bishopfox/bfdecrypt
- 采集方式: web_fetch https://raw.githubusercontent.com/bishopfox/bfdecrypt/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 在越狱 iOS 11.x 上解密 App Store 应用的实用工具（dylib，配合 bfinject 注入）；解密主二进制及框架/共享库，CRYPTID 置 0，生成可重签名的 decrypted IPA。
- 用法要点: 越狱设备用 bfinject 注入：`bash bfinject -P <AppName> -l dylibs/bfdecrypt.dylib`；完成后设备弹窗选择启动服务（端口 31336），电脑 `nc <device_ip> 31336 > decrypted.ipa` 拉取；或从 `/var/mobile/Containers/Data/Application/.../Documents/decrypted-app.ipa` 取；重签名后部署到非越狱设备。
- 限制: 仅测试于 Electra / LiberiOS（iOS 11.x）；需越狱 + bfinject；较新 iOS 未验证。
- 验证状态: ok（README 抓取成功，HTTP 200）