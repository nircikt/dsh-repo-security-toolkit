# axhlzy/il2cpphookscripts

- 来源 URL: https://github.com/axhlzy/il2cpphookscripts
- 采集方式: web_fetch https://raw.githubusercontent.com/axhlzy/il2cpphookscripts/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 基于 Frida 的 Unity libil2cpp.so 运行时解析脚本（il2cpp-hooker）；解析方法 m/类 c/字段 f/实例 lfs/lfp、方法参数 b/bt、nop n、detachAll D；批量 Hook B/BF/BN、setFunctionXXX 改返回值、setActive；封装 Interceptor.attach（A(...)）；findMethods/findClasses/callFunction/findExport；showMethodInfo/showGameObject/PrintHierarchy/showTypeParent/showAsm/seeHexA；JNI RegisterNatives Hook（实验）；QBDI 模拟执行（实验）。
- 用法要点: `npm install il2cpp-hooker -g`；`fat` 附加当前 app、`fat ${PackageName}` spawn；`fat -h` 选项（-r 引擎 qjs/v8、-f 启动函数、-l 日志）；或 `frida --codeshare axhlzy/il2cpphookscripts -U -f ${PackageName}`；源码 `npm run build & npm run compress`。
- 限制: 部分能力标注 testing/not stable（JNI Hook、QBDI、showComponents）；npm 包可能滞后，需用 GitHub Action Artifacts 替换 _Ufunc.js；codeshare 需外网。
- 验证状态: ok（README 抓取成功，HTTP 200）