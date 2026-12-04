# elkokc/reflector

## 元数据
- **仓库**: elkokc/reflector
- **区间**: batch-03b 第 111 个（105–125）
- **来源**: https://raw.githubusercontent.com/elkokc/reflector/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- Burp Suite 扩展：在浏览测试站点时**实时发现反射型 XSS**，并生成 Burp issue。
- 反射高亮：在 Response 标签中高亮反射位置；反射导航（响应页内箭头按钮跳转反射点）。
- 允许字符分析（Aggressive mode）：对每个反射参数追加测试请求，检测哪些特殊字符可被页面原样输出，据此定级（可显示特殊字符则 severity 标 high）。
- 上下文分析（Check context mode）：判断反射字符能否破坏页面语法，区分 HTML 标签注入、退出 JS 变量上下文等场景；issue 中标记 Context char（可断语法的字符）与 Other chars。
- Content-Type 白名单：仅对白名单内容类型工作，非 text/html 的自定义类型可能导致性能下降。
- Scope 限定：可只对 scope 内站点工作。
- 编译方式简单：JDK 1.7 下 `javac -d build src/burp/*.java` 再 `jar cf plugin.jar -C build burp` 打包为 Burp 插件。

## 用法
- 安装插件后打开被测 Web 应用，插件在发现反射时自动定义严重级别并生成 Burp issue。
- 每个 issue 包含：反射参数详情、反射中允许的符号、响应中反射值高亮、反射上下文分析。
- 开启 Aggressive mode 后，插件对每个反射参数组合发送测试载荷以确定可用的特殊符号。
- 开启 Check context 模式以获取可断语法的字符集合。
- 通过设置管理 Content-Type 白名单、Scope only、Aggressive mode、Check context。

## 限制
- 面向反射型 XSS 的被动/主动辅助检测，不覆盖存储型 XSS、DOM XSS 与服务端逻辑漏洞。
- Aggressive mode 会为每个反射参数追加请求，站点请求量与耗时增加，可能触发限速或 WAF。
- Content-Type 白名单外类型可能导致插件变慢；高并发/大响应场景未说明性能边界。
- 依赖 JDK 1.7 编译，较旧；未声明许可证，商用需确认授权。
- 对明显混淆/编码过的反射内容，符号分析可能产生误报或漏报，需人工复核 issue。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
