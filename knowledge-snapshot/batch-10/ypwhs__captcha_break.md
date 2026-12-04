# 知识卡片：ypwhs/captcha_break

- 来源：https://raw.githubusercontent.com/ypwhs/captcha_break/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
captcha_break：用深度学习破解 captcha 验证码。用 Keras 搭建深度卷积神经网络识别图片验证码（数字+大写字母），建议用显卡。提供两种方案：CNN 多分类（4 个 softmax 输出）与 CNN+双向 GRU+CTC Loss 序列识别。作者报告 CNN 模型 10.7MB、总体准确率 98.26%；CTC 模型 12.8MB、准确率 99.21%（PyTorch 版 99.57%）。

## 用法要点
- 环境：captcha 0.3、tensorflow-gpu 1.13.1、numpy 1.16.4、tqdm；可视化用 matplotlib/pandas/pydot/graphviz。
- 用 `captcha.image.ImageCaptcha` 生成训练图；实现 Keras `Sequence` 数据生成器（`__len__`/`__getitem__` 随机生成）。
- 训练：`model.fit_generator(..., workers=4, use_multiprocessing=True)`，配 EarlyStopping/CSVLogger/ModelCheckpoint；可降学习率续训。
- CTC 方案：CNN 特征 → Permute → TimeDistributed(Flatten) → 双向 CuDNNGRU → Dense，用 `K.ctc_batch_cost` 做 loss；评估用 `K.ctc_decode`。

## 限制
- 依赖旧版 tensorflow-gpu 1.13.1，与新版 TF/Keras 不兼容，需调整。
- 面向特定 captcha 库生成的验证码，对真实站点验证码需重新训练/适配。
- 未在本机训练/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机训练（shell 不可用）。