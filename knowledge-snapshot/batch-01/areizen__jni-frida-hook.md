# areizen/jni-frida-hook

- 来源 URL: https://github.com/areizen/jni-frida-hook
- 采集方式: web_fetch https://raw.githubusercontent.com/areizen/jni-frida-hook/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 快速 Frida 脚本，概览某函数触发的 JNI 调用并便于 Hook。在 agent.js 填 library_name 与 function_name，用 jni.hook_all 全量 Hook 概览，或用 Interceptor.attach + jni.getJNIFunctionAdress 精确 Hook 指定 JNI 函数（如 FindClass 打印字符串参数）。
- 用法要点: `pip install frida-tools --user`；`npm install frida-compile -g` 与 `npm install frida-compile`；编辑 agent.js（library_name 如 libsqlite.so、function_name 如 JNI_OnLoad）；`frida-compile agent.js -o _agent.js`；`frida -U -l _agent.js --no-pause -f <package_name>`。
- 限制: 需 frida-compile 构建；需填库名/函数名；示例为 Aperikube CTF；无 README 级深度说明。
- 验证状态: ok（README 完整抓取）