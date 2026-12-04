# extremecoders-re/pyinstxtractor

## 元数据
- **仓库**: extremecoders-re/pyinstxtractor
- **区间**: batch-03b 第 118 个（105–125）
- **来源**: https://raw.githubusercontent.com/extremecoders-re/pyinstxtractor/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:08+08:00（Asia/Singapore）
- **许可证**: GNU GPL v3.0

## 能力
- **PyInstaller Extractor**：提取 PyInstaller 打包的可执行文件内容的 Python 脚本。
- 自动修复 pyc 文件头，使 Python 字节码反编译器能识别；兼容 Python 2.x 与 3.x。
- 支持 PyInstaller 版本：2.0 至 6.19.0（含 6.18.0/6.19.0，README 列了完整测试清单），其他版本可能也能工作。
- 提取后可直接用反编译器（uncompyle6、Decompyle++/pycdc）反编译 pyc，还原源码逻辑。
- **原生支持 Linux ELF 二进制**提取，无需其他工具。
- 工作流：`python pyinstxtractor.py <filename>` → 提取 CArchive 与 PYZ 中的文件 → 得到 pyc → 反编译。
- 建议用打包可执行文件所用的 Python 版本运行脚本，避免 PYZ 解组错误。
- 相关工具：pyinstxtractor-ng（独立二进制版，无需 Python，支持加密 PyInstaller）、pyinstxtractor-web（Go + GopherJS 的浏览器版）。

## 用法
- `python pyinstxtractor.py <filename>`（Windows 同样适用，如 `X:\>python pyinstxtractor.py test.exe`）。
- 输出：提取 CArchive（如 59 个文件）与 PYZ 归档（如 133 个文件），找到入口点（如 pyiboot01_bootstrap.pyc、test.pyc），解包到目录。
- 后续：`uncompyle6.exe test.exe_extracted\test.pyc` 反编译。
- Linux ELF：直接运行脚本提取。
- 更多细节见 Wiki（Extracting-Linux-ELF-binaries、FAQ）。

## 限制
- 只针对 PyInstaller 打包产物；其他打包器（Nuitka、cx_Freeze 等）不支持。
- 依赖运行脚本的 Python 版本与打包版本接近，版本不匹配可能导致 PYZ 解组错误。
- 对加密/新版本 PyInstaller 的兼容性依赖版本清单；加密版需用 pyinstxtractor-ng。
- 提取结果包含字节码而非源码，仍需反编译器（uncompyle6/pycdc）才能还原逻辑，反编译对混淆/新语法可能失败。
- GPL v3 许可证，衍生使用需遵守 GPL 条款。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
