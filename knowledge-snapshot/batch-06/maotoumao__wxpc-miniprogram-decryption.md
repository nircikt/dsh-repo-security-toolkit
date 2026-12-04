# maotoumao/wxpc-miniprogram-decryption

- 来源: https://github.com/maotoumao/wxpc-miniprogram-decryption
- 采集方式: raw HEAD readme.md 404 → api readme (HTTP 200, readme.md base64 解码)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 4. 移动端逆向

## 能力
PC 微信小程序解包后 wxapkg 解密工具，nodejs 实现。主要用于电脑版小程序包的解密，具体指 PC 端上的 wxapkg 文件。原作者实现参考：https://github.com/BlackTrace/pc_wxapkg_decrypt

## 用法
```javascript
node wxmd.js decy <小程序id> <wxapkg文件的路径> [输出文件的路径(可选)]
```

## 限制
- README 极简，无更多细节说明。
- 面向 PC 端 wxapkg；作者称目前使用中未遇到加密包，兼容性以实测为准。
- 仅供学习研究，遵守微信平台规则。

## 验证
状态: 文档/源码分析
说明: HEAD README.md 404，改用 api readme 成功（readme.md，master 分支）。未安装/运行。