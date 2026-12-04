# angr/angr

- 来源 URL: https://github.com/angr/angr
- 采集方式: web_fetch https://raw.githubusercontent.com/angr/angr/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 平台无关的二进制分析框架（Python 3，UCSB Seclab / ASU SEFCOM / Shellphish）。反汇编与 IR 提升、程序插桩、符号执行、控制流分析、数据依赖分析、值集分析（VSA）、反编译。最常用操作 `p = angr.Project('/bin/bash')`；可 hook 地址、符号执行求解 CTF flag。
- 用法要点: 安装 `mkvirtualenv --python=$(which python3) angr && python -m pip install angr`；`import angr; project = angr.Project(path, auto_load_libs=False)`；`@project.hook(addr)` 定义钩子；`project.execute()` 符号执行；文档 https://docs.angr.io，API https://docs.angr.io/en/latest/api.html，示例 angr-doc/examples。
- 限制: 符号执行可能路径爆炸/性能开销大；学习曲线陡；依赖多个底层库（claripy/ailment 等）。
- 验证状态: ok（README 完整抓取）