# lucasfaudman/apkscan

- 来源: https://github.com/LucasFaudman/apkscan
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 2. 脱壳 / 反混淆 / 静态分析

## 能力
在反编译与反混淆 Android 文件后扫描 secrets、endpoints 与敏感数据。支持 .apk/.xapk/.dex/.jar/.class/.smali/.zip/.aar/.arsc/.aab/.jadx.kts。多反编译器/反混淆器：JADX、APKTool、CFR、Procyon、Krakatau、Fernflower（后四者需 enjarify-adapter 将 Dalvik 转 Java）。可自定义 secret locator 规则（SecretLocator JSON/YAML、secret-patterns-db YAML、gitleaks TOML、key-value），内置多套规则集（aws/azure/gcp/endpoints/curated 等）。输出 text/json/yaml，可按 file/locator 分组。并发可配（thread/process/main）。用于发现泄露密钥、后端攻击面、SSL pinning/root 检测等敏感位置。

## 用法
- 安装: `pip3 install apkscan` 或源码 `pip3 install -e .`
- 基本: `apkscan file-to-scan.apk`
- 指定规则集: `apkscan file.apk -r aws endpoints`
- 多文件+自定义规则+YAML: `apkscan -r rules.json -o out.yaml -f yaml -g locator -c file1.apk file2.apk`

## 限制
- 反编译内存密集，需按 RAM 调 workers。
- 部分反编译器需 Enjarify 转换。
- 扫描结果需人工复核误报；仅用于授权目标。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。