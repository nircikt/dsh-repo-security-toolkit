# m0bilesecurity/frida-mobile-scripts

- 来源: https://github.com/m0bilesecurity/frida-mobile-scripts
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 3. 动态插桩与 Hook

## 能力
常用 FRIDA 移动端脚本集合（Work in Progress），聚合社区脚本来源：Runtime Mobile Security (RMS)、FSecureLABS、Mediaservice、iddoeldor、dzonerzy、akabe1、Areizen、interference-security、dki、ay-kay、chaitin、lich4、fadeevab、federicodotta(Brida)、noobpk、enovella(fridroid-unpacker) 等。覆盖 SSL pinning 绕过、iOS DataProtection、Android APK 加解密拦截、iOS dump、动态 hook 等场景。

## 用法
- 克隆仓库，按需取用 `scripts/` 下对应 .js，用 `frida -U -f <pkg> -l script.js` 或 `frida -U <pkg> -l script.js` 加载
- 依赖 frida-server 运行于目标设备

## 限制
- README 极简（仅标题+credits），无逐脚本说明，需自行阅读源码。
- 质量/适配性参差，部分脚本可能过时。
- 仅用于自有/授权 App 测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。