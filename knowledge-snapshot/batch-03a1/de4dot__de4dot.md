# de4dot/de4dot

- 来源 URL: https://github.com/de4dot/de4dot
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/de4dot/de4dot/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: 开源（GPLv3）.NET 反混淆器与脱壳器，C# 编写，基于 dnlib 读写程序集。能力：内联方法、静态/动态解密字符串与其它常量、解密方法、移除代理方法、符号重命名（改可读名）、反虚拟化、解密资源与内嵌文件、移除篡改检测与反调试代码、控制流反混淆、恢复类字段、PE exe 转 .NET exe、移除混淆器垃圾类、修复部分 peverify 错误、恢复方法参数与字段类型。支持众多混淆器/壳：Agile.NET(CliSecure)、Babel.NET、CodeFort、CodeVeil、CodeWall、CryptoObfuscator、DeepSea、Dotfuscator、.NET Reactor、Eazfuscator.NET、Goliath.NET、ILProtector、MaxtoCode、MPRESS、Rummage、Skater.NET、SmartAssembly、Spices.Net、Xenocode。提供 GUI（拖放文件）与命令行：`-r` 递归、`-ru` 忽略未知、`-ro` 输出目录、`-d` 仅检测、`--preserve-tokens`/`--preserve-us`/`--preserve-blob`/`--preserve-sig-data`、`--keep-types`、`--dont-create-params`、`--dont-rename`/`--keep-names`、`--strtyp delegate --strtok ...` 动态解密、`-p` 强制指定混淆器（如 `sa`、`un`）、`--TYPE-name` 自定义重命名正则。
- 用法要点: 拖放 `de4dot.exe` 直接处理；批量：`de4dot -r c:\input -ru -ro c:\output`；检测：`de4dot -d -r c:\input` 或 `de4dot -d file1.dll file2.dll`；保元数据：`de4dot --preserve-tokens file1.dll`；禁重命名：`de4dot --dont-rename file1.dll`；动态解密字符串：`de4dot file1.dll --strtyp delegate --strtok 06012345 --strtok 060ABCDE`。
- 限制: 无技术支持；符号重命名无法恢复原始名称（原始名通常不在混淆程序集内）；涉及 WPF/XAML 时需禁用重命名；动态解密字符串会 `Assembly.Load()` 加载并执行程序集，可疑样本须在安全沙箱运行；仅面向 .NET 程序集；部分混淆器测试较少。
- 验证: README 抓取成功 HTTP 200，含特性、支持混淆器列表、详细命令行用法与注意事项。
- 验证状态: ok（README 抓取成功，HTTP 200）
