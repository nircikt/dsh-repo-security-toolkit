# outlaws-bai/galaxy

- 来源: https://github.com/outlaws-bai/Galaxy
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/outlaws-bai/galaxy/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: Galaxy（MITM Decryption）——让加密流量像明文一样测试的 Burp 插件。写好自定义 hook 后自动解密后续代理流量；可与 sqlmap、xray 联动（右键把解密后明文请求发去扫描，得到明文响应）；适用于 Burp 的 Proxy/Repeater/Intruder/Scanner 多模块。适用加密算法组合/自定义/动态密钥场景。
- 用法: 从 Releases 下载，`Extensions -> Add -> Select File -> Next` 安装；`build.gradle -> shadowJar`（gradlew shadowJar）自构建；需 Burp ≥ v2023.10.3.7、JDK21；配合靶场 GalaxyDemo 练习。
- 限制: 需自行逆向出加解密逻辑并具备代码能力；仅供授权渗透测试；参考 HaE、sqlmap4burp-plus-plus。
- 验证: 文档/源码分析（仅采集 README，未安装）。