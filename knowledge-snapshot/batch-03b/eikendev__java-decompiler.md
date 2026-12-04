# eikendev/java-decompiler

## 元数据
- **仓库**: eikendev/java-decompiler
- **区间**: batch-03b 第 108 个（105–125）
- **来源**: https://raw.githubusercontent.com/eikendev/java-decompiler/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 仓库自带 LICENSE（badge 显示 MIT）

## 能力
- 一个容器、五个反编译引擎：把 JAR/WAR/EAR/class/APK/DEX 一次性跑多个反编译器，每个引擎输出独立目录，便于交叉比对。
- 内置引擎：CFR 0.152（现代 Java 特性）、Vineflower 1.12.0（JetBrains Fernflower 活跃维护分支，支持 Kotlin）、Procyon 0.6.0、jadx 1.5.6（APK/DEX + 反混淆）、Krakatau v2（混淆/畸形 class 的健壮反汇编，输出 .j）、dex2jar 2.4.38（DEX→JAR 供 JVM 引擎读取）、astyle（统一格式化输出）。
- 容器化交付：镜像发布于 `ghcr.io/eikendev/java-decompiler:latest`，支持 linux/amd64 与 linux/arm64，Apple Silicon 原生运行；Podman 可用（`--userns=keep-id`）。
- 输入/输出约定：`infiles`（待反编译文件）、`libfiles`（依赖 JAR，帮助 CFR/Vineflower 解析类型）、`outfiles`（每个输入每个引擎一个目录）。
- 容错与并行：引擎并行运行，单个引擎崩溃不阻塞其他引擎；已有输出目录跳过，重跑只处理新文件；任一引擎失败退出码为 2，原因见 .log。
- AI 辅助逆向工作流：反编译输出为纯源码文件，可直接投喂给 Claude Code/Cursor 等 LLM 做摘要、改名、行为分析；Krakatau 反汇编是 JVM 实际所见，不依赖反编译器启发式。
- 安全与供应链：非特权用户运行、输入卷可只读挂载、所有工具固定版本从上游 GitHub Release 拉取、镜像带 SBOM 与签名构建来源（`gh attestation verify`）、每周重建以纳入 Debian 安全更新。

## 用法
- 创建三个相邻目录 `infiles`、`libfiles`、`outfiles`，然后：
  `docker run --rm -ti --user "$(id -u):$(id -g)" -v "$PWD/infiles:/infiles:ro" -v "$PWD/libfiles:/libfiles:ro" -v "$PWD/outfiles:/outfiles" ghcr.io/eikendev/java-decompiler:latest`
- 输出：`outfiles/app.jar-cfr/`、`app.jar-vineflower/`、`app.jar-procyon/`、`app.jar-jadx/`、`app.jar-krakatau/`（各带 .log）。
- 选项（环境变量）：`DECOMPILERS`（默认全部五引擎）、`JOBS`（并发上限 4）、`JAVA_OPTS`/`JAVA_XMX`、`FORMAT`（astyle 重排，默认 1）、各引擎 `*_ARGS`、`JADX_ANDROID_ARGS`（默认 `--deobf`）。
- 开发：`make build` / `make test` / `make check`（shellcheck）；版本在 Dockerfile 顶部手改，Release Please 发版。

## 限制
- 依赖容器运行时（Docker/Podman），无本机二进制发布；镜像每周重建，版本滞后于上游最新修复。
- 每个引擎结果可能互相矛盾，需要人工/LLM 交叉验证；无任何引擎能覆盖所有混淆与畸形字节码。
- `libfiles` 需手工准备，缺失依赖会影响类型解析；Krakatau 输出是反汇编而非源码。
- 五个引擎的输出目录会随输入增多而膨胀，未内置清理与增量缓存管理。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
