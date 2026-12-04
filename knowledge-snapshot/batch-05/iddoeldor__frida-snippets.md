# iddoeldor/frida-snippets

- 来源: https://github.com/iddoeldor/frida-snippets
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/iddoeldor/frida-snippets/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Frida 脚本片段合集，按平台分类：Native、Android、iOS、Windows（Windows 标注暂无）。
- 覆盖：加载 C/C++ 模块、一次性 watchpoint、socket 活动、拦截 open、执行 shell、列模块、记录 SQLite 查询、内存扫描/dump、Stalker、C++ demangle、early hook 等。
- Android：Binder 事务、系统属性、类枚举、Toast、WiFi/代理、IMEI、Android ID、FLAG_SECURE 绕过、步数、广播接收器等。
- iOS：OS Log、alert、文件访问、类观察、UUID、Cookie 提取、类层级、截图、SSH 命令记录。
- 附带 Sublime/Vim snippet、JEB Java hook 生成器、SSL keylog 脚本。

## 用法
- `frida -Uf com.app -l script.js --no-pause` 加载对应片段。
- JEB：`curl -o .../FridaCodeGenerator.py https://raw.githubusercontent.com/iddoeldor/frida-snippets/master/scripts/FridaCodeGenerator.py`，光标置于方法签名按 Ctrl+Shift+Z。

## 限制
- 为片段合集，非独立工具，需配合 Frida 运行时与已 root/越狱设备。
- 部分输出示例标注 TODO，未完整验证。
- 许可证未在 README 明确标注。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
