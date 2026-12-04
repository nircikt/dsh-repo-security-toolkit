# ackites/killwxapkg

- 来源 URL: https://github.com/ackites/killwxapkg
- 采集方式: web_fetch https://raw.githubusercontent.com/ackites/killwxapkg/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 纯 Golang 实现的微信小程序自动化反编译工具。自动解密、自动解包（Json/JS/Html 美化）、还原源代码工程目录结构（Json/JS/Wxml/Wxss）、Hook 小程序动态调试开启 F12（仅 Windows，支持多版本）、重新打包 wxapkg（监听文件夹自动打包）、敏感数据导出。
- 用法要点: 下载 release 或 `go build`；`-id=<AppID> -in=<文件/目录> -out=<输出目录> [-ext=.wxapkg] [-restore] [-pretty] [-noClean] [-hook] [-save] [-repack=<目录>] [-watch] [-sensitive]`；`-hook` 先启动微信（建议小号，有封号风险）；`-repack` 仅支持未解析源文件、一次一个；AppID 即微信开发者工具中文件夹名。
- 限制: Hook/F12 仅 Windows 且建议小号；不支持小游戏；UPX 压缩可能误报；repack 限制多；仅供学习交流需遵守网络安全法。
- 验证状态: ok（README 完整抓取）