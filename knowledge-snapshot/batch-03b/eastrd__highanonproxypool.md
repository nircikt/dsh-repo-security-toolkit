# eastrd/highanonproxypool

## 元数据
- **仓库**: eastrd/highanonproxypool
- **区间**: batch-03b 第 105 个（105–125）
- **来源**: https://raw.githubusercontent.com/eastrd/highanonproxypool/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- 高匿代理池（ProxyPool）：采集、验证、管理高匿代理的 Python 项目。
- 模块设计（开发日志体现的演进）：
  - 数据库模块：记录 ip、端口、协议三要素，SQLite 去重，Add/Delete/Fetch_all。
  - 代理库模块：check 验证（用 icanhazip 做匿名检测），多线程验证，异常捕捉。
  - 爬虫模块：多线程代理采集，单文件多函数、每函数一个爬虫，一发驱动全部。
  - 信息池模块：启动代理与爬虫模块，实时获取各模块状态并提供命令行交互。
  - CUI 交互界面：命令行交互核心框架、LOGO、线程共享变量修复、验证线程数设置、Web 服务器开关选项。
  - Web 页面交互与 REST API（GET 参数）——README 标注为待做。
- 演进记录（12月3日—23日）：重构模块组成、多线程验证、代理获取与验证一体化、修复 requests 代理大小写 bug、线程共享变量 bug、等待时间优化等。

## 用法
- 克隆仓库，按模块结构运行爬虫采集代理、验证并入库；通过 CUI 命令行交互管理（设置验证线程数、开关 Web 服务器等）。
- Web 交互与 REST API 尚未实现（待做项）。

## 限制
- 项目处于早期开发阶段：Web 页面交互、REST API、CUI 验证线程数设置、工具说明、可扩展 config 模式、更多代理爬虫、多步网络连接测试、X-Forwarded-For 检测、数据库同步锁优化均列为"待做"。
- 匿名检测依赖 icanhazip 等外部服务，可用性与速率受限。
- 未声明许可证；无测试与文档保障，稳定性与可维护性有限。
- 公开代理池的代理质量与匿名性无法保证，生产使用风险高。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
