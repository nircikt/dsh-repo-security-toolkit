# bootleg/ret-sync

- 来源 URL: https://github.com/bootleg/ret-sync
- 采集方式: web_fetch https://raw.githubusercontent.com/bootleg/ret-sync/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 调试器（WinDbg/GDB/LLDB/OllyDbg/OllyDbg2/x64dbg）与反汇编器（IDA/Ghidra/Binary Ninja）同步插件集；同步图/反编译视图与调试状态、ASLR 自动重基、注释/命令输出从调试器传到反汇编器、多 IDB/GPR 同时同步、跨主机/VM；含独立 Python 库；qb-sync 的 fork。
- 用法要点: 各端插件按 README 安装（IDA 复制 SyncPlugin.py+retsync 到 plugins，Alt-Shift-S 运行；Ghidra 装 dist zip；WinDbg 复制 sync.dll 后 `.load sync`+`!sync`；GDB `source sync.py`）；`.sync` INI 配置（[INTERFACE] host/port、[ALIASES]、[INIT] context、use_raw_addr）；调试器命令 `sync/syncoff/cmt/fcmt/lbl/cmd/bc/idblist/jmpto/translate` 等。
- 限制: 无认证/加密；IDA 需 9.2+（旧版用 ida9.2 tag）；Binary Ninja/LLDB/OllyDbg/x64dbg 支持为实验性；自修改代码不支持；默认端口 9100 与 Logitech Updater 冲突；GPLv3（BN 插件 MIT）。
- 验证状态: ok（README 抓取成功，HTTP 200）