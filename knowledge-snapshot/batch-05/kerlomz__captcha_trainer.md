# kerlomz/captcha_trainer

- 来源: https://github.com/kerlomz/captcha_trainer
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kerlomz/captcha_trainer/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 基于深度学习的图像验证码解决方案，可处理字符粘连重叠/透视变形/模糊/噪声等干扰。
- 基于 TensorFlow 1.14，网络结构含卷积层、循环层（LSTM/GRU）、转录层（CTC 解码）。
- 可视化模型配置，全程无需改代码，按模板生成 model.yaml。
- 项目化管理，支持多任务独立空间、模型热拔插与版本迭代。
- 支持 CNN5/ResNet50/DenseNet + CrossEntropy 组合，支持不定宽输入、数据增广（二值化/模糊/旋转/椒盐噪声等）。
- 提供 Windows GPU 编译版，0 基础建模。

## 用法
- 下载编译版：见 Releases。
- GPU 环境：装 CUDA/cuDNN，`pip install tf-nightly-gpu==2.8.0.dev20211021`（或第三方 whl）。
- Python 环境：Python 3.8 + virtualenv + `pip install -r requirements.txt`。
- 流程：采集标注样本 → 打包 TFRecords（`make_dataset.py 项目名` 或 app.py 中 Make Dataset）→ 配置 model.yaml → 训练（`trains.py 项目名` 或 app.py Start Training）→ Compile 编译 pb 模型。
- 部署服务见 kerlomz/captcha_platform。

## 限制
- 许可证：MIT。
- 基于 TensorFlow 1.14，版本较老，环境搭建成本高。
- 部署识别无需 GPU（CPU 推理即可，实测 i7-9700k 约 1-15ms）。
- README 声明以研究学习为目的，禁止非法用途。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
