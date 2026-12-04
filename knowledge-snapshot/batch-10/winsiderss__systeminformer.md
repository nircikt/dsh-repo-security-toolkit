# 知识卡片：winsiderss/systeminformer

- 来源：https://raw.githubusercontent.com/winsiderss/systeminformer/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
System Informer（前身 Process Hacker）：免费、强大、多用途工具，监控系统资源、调试软件、检测恶意软件。功能：系统活动详细概览（高亮）、资源占用图表统计、查文件被哪个进程占用、查看/关闭活动网络连接、实时磁盘访问、内核态/WOW64/.NET 栈回溯、超越 services.msc 的服务管理、便携免安装。Windows 10+（32/64 位）。

## 用法要点
- 构建：需 Visual Studio 2022+；克隆后在 `build/` 运行 `build_init.cmd`（仅首次/更新时），再运行 `build_release.cmd`，或加载 `SystemInformer.sln` / `Plugins.sln`。
- 便携设置：与 SystemInformer.exe 同目录放空文件 `SystemInformer.exe.settings.xml`，设置即存到 U 盘。
- 下载：systeminformer.com/downloads 及 GitHub Releases。
- 反馈：GitHub issue tracker。

## 限制
- 许可证 MIT（100% 免费软件）。
- 仅 Windows 10 及以上。
- 面向本人授权的系统诊断/分析。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机构建/运行（shell 不可用）。