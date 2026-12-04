# f8left/fupk3

## 元数据
- **仓库**: f8left/fupk3（实际仓库名 F8LEFT/FUPK3）
- **区间**: batch-03b 第 121 个（105–125）
- **来源**: https://raw.githubusercontent.com/F8LEFT/FUPK3/master/Readme.md （HTTP 200；raw HEAD 404 → api.github.com readme 返回 master/Readme.md → 降级 master 分支成功）
- **采集方式**: web_fetch raw HEAD（404）→ api.github.com readme（base64 中文）→ raw master/Readme.md 原文
- **采集时间**: 2026-12-04T08:08+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- **FUPK v3**：早期 Android **半自动脱壳机**，基于 Android 系统 KTU84P (4.4.4_r1) 定制开发，可脱未被 V 化（未变成 odex/VDex）的 smali 函数。
- 原理（README 简述 + 代码注释）：
  1. 遍历 `gDvm` 中的 `dvmUserDexFiles` 结构，获取所有已加载 dex 的 cookie。
  2. 对内存中 dex 遍历触发函数，在解析器处插桩，截取解密后的 code_item，截取后直接返回不执行该函数。
  3. 对截取出的数据进行重组，生成 dex 文件。
  4. 用修改过的 smali/baksmali 对 dump 下来的 dex 做修复（借助 FUnpackServer）。
  5. Android 修改过的源码额外记录为 patch（dalvik/vm 与 frameworks/base/core/java/android/app）。
- 组件：FUpk3（Android Studio Android 应用，手机端 UI，脱壳触发器）、FUnpackServer（IDEA Java 服务端，fatjar，dex 重构）、hammerhead.zip（Nexus5 定制刷机包）、upkserver-2.2.3-dev-fat.jar、fupk3.apk。
- 局限与警示（作者原话）：当前市面上的壳基本已对该工具做了 anti；这类脱壳机一旦放出去就不会再更新；思路比方法重要，多动手改改依旧能通杀所有壳。
- 使用前需改特征：导出函数名、配置文件名、包名、脱壳魔数等，避免被壳检测。

## 用法
- 仅支持 Nexus5 (hammerhead)；其他机型需自行按编译选项编译。
- 刷机：`adb reboot bootloader` → `fastboot -w update hammerhead.zip` → root。
- 安装：`adb install fupk3.apk`；手机端打开 FUpk3，点图标选择要脱壳的应用，点 UPK 脱壳。
- Logcat 过滤 LOG TAG：`F8LEFT`；信息界面中脱壳成功的 dex 显示为蓝色，失败为红色。
- 可能部分 dex 一次脱不完整，多点几次 UPK，工具自动重试。
- dump 出的 dex 位于 `/data/data/<pkgname>/.fupk3`；点 CPY 拷贝到 `/data/local/tmp/.fupk3`；`adb pull /data/local/tmp/.fupk3 localFolder` 导出。
- 重构：`java -jar upkserver.jar localFolder` 生成修复后的 dex。
- 自行编译：下载 Android 源码 KTU84P → 复制 AndroidSource 目录下 dalvik/vm 与 frameworks/base/core/java/android/app 替换源码 → 编译刷机 → Android Studio 编译 FUpk3（或 `./gradlew clean assembleRelease` 签名安装）→ IDEA 编译 FUnpackServer（或 `./gradlew :upkserver:fatjar`）。
- 详见 Other.md 与代码注释。

## 限制
- 锁死 Nexus5 hammerhead 与 Android 4.4.4_r1 (KTU84P)，新机型/新系统需自行移植与编译，模拟器未验证。
- 主流加固壳已对该工具做 anti，实际命中率大幅下降；作者已停更，不再处理 issues。
- 只能脱未被 V 化的 smali 函数；对全 V 化（odex/vdex）场景无效。
- 需要真机 root + 刷定制系统，操作有变砖风险；调试过程依赖人工多点几次 UPK（半自动）。
- 未声明许可证；仓库为历史脱壳研究样本，仅供学习与研究。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200，经 api 降级到 master/Readme.md），未运行实测。
