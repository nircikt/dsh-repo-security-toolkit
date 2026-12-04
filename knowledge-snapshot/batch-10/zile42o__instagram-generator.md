# 知识卡片：zile42o/instagram-generator

- 来源：https://raw.githubusercontent.com/zile42o/instagram-generator/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
instagram-generator：Python 编写的 Instagram 账号生成器，使用代理与 sms-activate.org API 接码。生成的账号写入 `results.txt`。

## 用法要点
- 在 `generator.py` 中：第 13 行填入 sms-activate.org KEY；第 96–99 行配置住宅代理认证；第 359 行把国家设置成与代理一致。
- 运行后结果在 `results.txt`。

## 限制
- README 附免责声明：Instagram ToS 严格禁止任何形式的自动化，代码仅供教育用途。
- 依赖第三方接码与住宅代理，可用性/成本受上游影响。
- 未在本机运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。