# 知识卡片：zhaipro/easy12306

- 来源：https://raw.githubusercontent.com/zhaipro/easy12306/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
easy12306：用深度学习识别 12306 验证码的图片文字识别工具。需要两个数据集/模型：文字识别 model.h5、图片识别 12306.image.model.h5。可识别图片中的文字并标注位置，也能识别前所未见的图片（输出可信度与类别编号）。3.0.0 版本改用相似图搜索。

## 用法要点
- 下载识别器数据（百度网盘 / Google Drive 链接）。
- 运行：`python3 main.py <img.jpg>`（示例输出文字与行列位置）。
- 识别新图片：`python3 mlearn_for_image.py 8.jpg`（输出可信度与类别编号，编号见 `texts.txt`）。
- 设计思路见仓库 Wiki。

## 限制
- README 未显式写许可证（以仓库 LICENSE 为准）。
- 依赖预训练模型文件与旧版依赖，针对 12306 验证码场景。
- 未在本机运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。