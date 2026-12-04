# kjcracks/clutch

- 来源: https://github.com/kjcracks/clutch
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kjcracks/clutch/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 高速 iOS 解密工具，支持 iPhone/iPod Touch/iPad，支持各 iOS 版本、架构与多数二进制。
- 仅用于教育与安全研究。
- 功能：打印已安装应用、dump 指定 bundleID 为 .ipa、仅 dump 二进制文件、清理临时目录、版本显示。
- 依赖越狱的 iOS 设备（8.0+）。

## 用法
- 命令行：`Clutch [OPTIONS]`。
- 选项：`-b/--binary-dump`、`-d/--dump`、`-i/--print-installed`、`--clean`、`--version`、`-?/--help`。
- 构建：Xcode（`xcodebuild clean build`）或 CMake（iPhoneOS toolchain）。
- 安装：`scp ./build/Clutch root@<ip>:/usr/bin/Clutch`，iproxy 下 `scp -P 2222`，unc0ver 越狱需 `inject /usr/bin/Clutch`。
- 大框架应用 dump 可能段错误，需 `ulimit -n 512`。

## 限制
- 需要越狱 iOS 设备与 Xcode/命令行工具。
- 依赖 optool、ZipArchive、MiniZip 等库。
- 面向 iOS 应用解密/IPA 提取研究。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
