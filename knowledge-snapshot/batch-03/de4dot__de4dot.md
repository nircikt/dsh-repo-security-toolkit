# de4dot/de4dot

## 元数据
- **仓库**: de4dot/de4dot
- **区间**: batch-03 第 90 个（84–125）
- **来源**: https://raw.githubusercontent.com/de4dot/de4dot/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: GPLv3

## 能力
- 开源 .NET 反混淆器与解包器（C# 编写，基于 dnlib 读写程序集）。
- 尽力将打包/混淆的程序集还原到接近原始状态；多数混淆可完全还原（如字符串加密），符号重命名无法还原原始名（原名通常不在混淆后的程序集里）。
- 功能：内联方法、静态/动态解密字符串与其他常量、解密方法、去除代理方法（delegate 转发）、符号重命名（人类可读）、去虚拟化（devirtualize）、解密资源与嵌入文件、移除篡改检测代码、移除反调试代码、控制流反混淆（修复花指令）、恢复类字段、PE exe 转 .NET exe、去除混淆器垃圾类、修复 peverify 错误、恢复方法参数与字段类型。
- 支持的混淆器/打包器：Agile.NET (CliSecure)、Babel.NET、CodeFort、CodeVeil、CodeWall、CryptoObfuscator、DeepSea Obfuscator、Dotfuscator、.NET Reactor、Eazfuscator.NET、Goliath.NET、ILProtector、MaxtoCode、MPRESS、Rummage、Skater.NET、SmartAssembly、Spices.Net、Xenocode。
- 使用方式：拖放文件到 de4dot.exe；命令行批量（`-r` 递归、`-ru` 忽略未知文件、`-ro` 输出目录）；`-d` 仅检测混淆器（`-d -r c:\input`）；多程序集同时反混淆以保持引用一致。
- 选项：`--preserve-tokens`（保留元数据 token，含 `--preserve-us`/`--preserve-blob`/`--preserve-sig-data`）、`--keep-types`、`--dont-create-params`、`--dont-rename`、`--keep-names pem`、自定义重命名正则（`--TYPE-name`）、强制检测（`-p sa` / `-p un`）、动态解密字符串（`--strtyp delegate --strtok 06012345`，需内存加载执行）。
- 二进制从 GitHub Actions 构建服务器获取。

## 用法
```powershell
# 拖放或批量
de4dot -r c:\input -ru -ro c:\output

# 仅检测
de4dot -d -r c:\input
de4dot -d file1.dll file2.dll file3.dll

# 保留 token
de4dot --preserve-tokens --keep-types file1.dll
de4dot --dont-create-params --preserve-tokens file1.dll

# 强制检测 + 不重命名
de4dot file1.dll -p un
de4dot --dont-rename file1.dll file2.dll

# 动态解密字符串（需沙箱）
de4dot file1.dll --strtyp delegate --strtok 06012345 --strtok 060ABCDE
```

## 限制
- **无技术支持**（"It's FREE but there's NO SUPPORT"），需自行更新或查论坛。
- 动态解密字符串、内存加载执行的场景需在安全沙箱中运行（疑似恶意文件时）。
- 符号重命名无法还原原始名称；WPF/Silverlight 场景建议禁用重命名。
- 对新混淆器版本可能不识别，需自行适配；作者声明未来版本可能变化行为。
- GPLv3 许可，注意衍生作品的许可义务。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
