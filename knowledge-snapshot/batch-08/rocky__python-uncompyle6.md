# rocky/python-uncompyle6

- 来源: https://github.com/rocky/python-uncompyle6
- 采集方式: raw HEAD README 404、raw main README 404 → api.github.com readme (HTTP 200, README.rst, master)
- 时间: 2026-12-04T07:49+08:00
- 能力: 原生 Python 跨版本字节码反编译与反汇编工具。uncompyle6 将 Python 字节码翻译回等价 Python 源码，覆盖 1.0 到 3.8（越过 Python 2 的发布版、支持部分 3.x）。uncompyle2/uncompyle3 沿用同一代码，分别面向 2.x 与 3.x。用于理解/恢复/调试 Python 字节码程序。
- 用法: 对 Python 3.11+ 用 `pip install uncompyle6`；旧版从 GitHub Releases 区装；`uncompyle6 compiled-python-file.pyc`；验证 `uncompyle6 -t <code>`；仅反汇编 `uncompyle6 -d`。
- 限制: 当前不再维护（维护到 3.8），Python 3.9+ 字节码重大变更使其不可用；源码文件不保证反编译完整；字节码改写（python2exe、pyinstxtractor 等）会破坏反编译。
- 验证: HEAD/main README 404，GitHub API 返回 README.rst（200，base64），解码确认是 uncompyle6 的 rST 文档。