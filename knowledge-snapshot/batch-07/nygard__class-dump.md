# nygard/class-dump

- 来源: https://github.com/nygard/class-dump
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nygard/class-dump/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: 命令行工具，检查 Mach-O 文件的 Objective-C 段，生成类/分类/协议的声明（等价 otool -ov 但以正常 ObjC 声明呈现）。支持 -a 实例变量偏移、-A 实现地址、-C 正则过滤、-H 生成头文件、-r 递归展开框架、-s/-S 排序、--arch/--list-arches、--sdk-ios/--sdk-mac/--sdk-root。
- 用法: `class-dump [options] <mach-o-file>`；`class-dump /System/Library/Frameworks/AppKit.framework`；`class-dump UIKit.framework -r --sdk-ios 4.3` 递归展开。
- 限制: 仅 Mach-O 的 ObjC 段（非 Swift/其它）；GPL v2；老工具（3.5，64 位）。
- 验证: 文档/源码分析（仅采集 README，未运行）。