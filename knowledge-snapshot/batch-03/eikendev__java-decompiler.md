# eikendev/java-decompiler

## 元数据
- **仓库**: eikendev/java-decompiler
- **区间**: batch-03 第 108 个（84–125）
- **来源**: https://raw.githubusercontent.com/eikendev/java-decompiler/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 明确（镜像 ghcr.io/eikendev/java-decompiler，需查仓库 LICENSE）

## 能力
- Java 反编译器容器：一个容器内集成五种反编译引擎，投入 JAR 或 APK，每个引擎产出一份源码树。
- 动机：没有单一反编译器能全对——混淆代码、非常规编译器（Kotlin、Scala、Groovy）、手工构造字节码会让各引擎在不同位置失败，最快的方式是跑多个并比较；同时省去安装五个反编译器及其 Java/Rust 工具链的麻烦，一个镜像即可。
- 定位 AI 辅助逆向的前端：模型处理源码而非字节码，把镜像指向 JAR，让 AI 助手读 `./outfiles`。
- 包含工具：CFR 0.152、Vineflower 1.12.0（JetBrains Fernflower 活跃 fork，支持 Kotlin）、Procyon 0.6.0、jadx 1.5.6（APK/DEX 与 JAR，带反混淆）、Krakatau v2（抗混淆/畸形 class 文件的反汇编）、dex2jar 2.4.38（DEX→JAR 供 JVM 引擎读取 APK）、astyle（统一格式化）。
- 输出结构：`outfiles/app.jar-cfr/`、`app.jar-vineflower/`、`app.jar-procyon/`、`app.jar-jadx/`、`app.jar-krakatau/`（.j 反汇编），各引擎带 `.log`；APK 先经 jadx，再 dex2jar 转 JAR 后跑 JVM 引擎。
- 特性：已有输出目录跳过，只处理新增文件；引擎并行运行，单个引擎崩溃不影响其他；任一引擎失败退出码 2，原因在 `.log`。
- 选项（环境变量）：`DECOMPILERS`（默认五引擎）、`JOBS`（默认 CPU 数，最多 4）、`JAVA_OPTS`（默认 MaxRAMPercentage=25）、`JAVA_XMX`、`FORMAT`（astyle 重排，默认 1）、`CFR_ARGS`/`VINEFLOWER_ARGS`/`PROCYON_ARGS`/`JADX_ARGS`/`KRAKATAU_ARGS`、`JADX_ANDROID_ARGS`（默认 `--deobf`）。
- 安全：非特权用户运行，输入卷可只读挂载；工具固定版本从上游 GitHub release 拉取；双架构 GitHub Actions 构建，含 SBOM 与签名构建证明（`gh attestation verify`）；每周重建以纳入 Debian 安全更新。
- 镜像：`ghcr.io/eikendev/java-decompiler:latest`（linux/amd64、linux/arm64）。

## 用法
```bash
mkdir -p infiles libfiles outfiles
docker run --rm -ti --user "$(id -u):$(id -g)" \
  -v "$PWD/infiles:/infiles:ro" \
  -v "$PWD/libfiles:/libfiles:ro" \
  -v "$PWD/outfiles:/outfiles" \
  ghcr.io/eikendev/java-decompiler:latest
```
仅最强两引擎、各 8G 堆：
```bash
docker run --rm --user "$(id -u):$(id -g)" -e DECOMPILERS=cfr,vineflower -e JAVA_XMX=8G \
  -v "$PWD/infiles:/infiles:ro" -v "$PWD/libfiles:/libfiles:ro" -v "$PWD/outfiles:/outfiles" \
  ghcr.io/eikendev/java-decompiler:latest
```
Podman 用 `--userns=keep-id`；SELinux 加 `:Z`。AI 工作流：容器跑完后在助手里打开 `./outfiles`，交叉对比 `-cfr` 与 `-vineflower`，顽固方法看 `-krakatau` 反汇编。

## 限制
- 需要 Docker/Podman 环境；镜像仅 linux 架构，Windows/macOS 经容器运行。
- 反编译引擎对混淆/畸形输入的成功率不保证，需多引擎交叉比对。
- 依赖上游工具版本，更新需重构建镜像（每周自动重建）。
- 许可证未在 README 明示，商用需确认；处理不可信输入建议只读挂载。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未运行容器实测。
