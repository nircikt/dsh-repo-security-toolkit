# nixos/patchelf

- 来源: https://github.com/nixos/patchelf
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nixos/patchelf/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:48+08:00
- 能力: 修改现有 ELF 可执行文件与库的小工具：改 ELF 解释器（--set-interpreter）、改/缩 RPATH（--set-rpath/--shrink-rpath，--allowed-rpath-prefixes）、增删改 DT_NEEDED 依赖（--add-needed/--remove-needed/--replace-needed）、改 SONAME、--build-resolution-cache 预解析依赖写入 .note.nixos.ldcache。
- 用法: 源码构建（Autotools `./bootstrap.sh && ./configure && make && make check`；或 CMake+Ninja；或 Meson；或 `nix build`）；运行 `patchelf --set-rpath /opt/lib my-program` 等。
- 限制: 仅 ELF（非 PE/Mach-O）；修改二进制需谨慎备份；GPL v3。
- 验证: 文档/源码分析（仅采集 README，未编译）。