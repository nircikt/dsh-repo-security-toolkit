# perfare/assetstudio

- 来源: https://github.com/Perfare/AssetStudio
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/perfare/assetstudio/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: Unity 资源/AssetBundle 浏览、提取与导出工具（支持 Unity 3.4–2022.1）。可导出 Texture2D（png/tga/jpeg/bmp）、Sprite、AudioClip（mp3/ogg/wav/m4a/fsb，FSB 转 WAV）、Font（ttf/otf）、Mesh（obj）、TextAsset、Shader、MovieTexture、VideoClip、MonoBehaviour（json）、Animator（带 AnimationClip 导出 FBX）；可加载/解包 AssetBundle。
- 用法: 需 .NET Framework 4.7.2 或 .NET Desktop Runtime 5/6；File-Load file/folder 加载，File-Extract 解包，Export 菜单导出，Model 菜单导出模型；MonoBehaviour 首次需选程序集目录（Il2Cpp 先用 Il2CppDumper 生成 dummy dll）；构建需 VS2022 + FBX SDK 2020.2.1。
- 限制: 与 Unity Technologies 无关联；大 AssetBundle 直接内存加载耗内存（建议先 Extract）；MonoBehaviour 需正确程序集。
- 验证: 文档/源码分析（仅采集 README，未运行）。