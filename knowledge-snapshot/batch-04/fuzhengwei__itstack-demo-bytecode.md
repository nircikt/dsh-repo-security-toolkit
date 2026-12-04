# fuzhengwei/itstack-demo-bytecode

- 来源: https://github.com/fuzhengwei/itstack-demo-bytecode
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/fuzhengwei/itstack-demo-bytecode/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 小傅哥《字节码编程》文章配套源码。覆盖 ASM（字节码操作类/方法、JavaAgent+ASM 插桩采集方法名/入参出参/耗时、给所有方法加 TryCatch）、Javassist（helloworld、属性/多入参出参、运行时重载类替换输出、插桩监控入参出参异常、Bytecode 指令码生成自定义注解）、Byte Buddy（HelloWorld、监控耗时动态获取出入参、委托实现抽象类并注入注解）、基于 JavaAgent 的全链路监控系列（耗时、ByteBuddy、JVM 内存与 GC、ThreadLocal 链路追踪、应用级监控）。
- 用法: 按目录/文章对照学习，各 demo 为独立 Java 工程；配合 bugstack.cn 文章使用。
- 限制: 教学示例代码，非生产工具；依赖各文章对应版本；价值在教程而非可直接复用组件。
- 验证: README 为前言+作者介绍+完整文章目录（ASM/Javassist/ByteBuddy/JavaAgent 链接），内容自洽。
- 验证状态: 文档/源码分析