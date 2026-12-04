# nickliqian/cnn_captcha

- 来源: https://github.com/nickliqian/cnn_captcha
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nickliqian/cnn_captcha/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:48+08:00
- 能力: 用 TensorFlow 实现 CNN 识别字符型图片验证码的完整工程，封装校验/训练/验证/识别/API 模块。含数据集校验拆分（verify_and_split_data.py）、训练（train_model.py）、批量验证（test_batch.py）、Flask Web 识别接口（webserver_recognize_api.py，默认 6000/b）、在线识别示例、压力测试；支持多模型部署与 GPU。
- 用法: `pip install -r requirements.txt`；改 conf/sample_config.json 与 captcha_config.json；`python3 verify_and_split_data.py` 拆分数据集；`python3 train_model.py` 训练；`python3 webserver_recognize_api.py` 起服务；requests POST 图片到 `/b` 返回 JSON {time,value}。
- 限制: 仅静态字符型验证码（点选/拖拽需参考 darknet_captcha）；TensorFlow 版本较旧；已知若干 BUG（PyCharm 工作空间、内存增长、多模型 Graph 冲突）。
- 验证: 文档/源码分析（仅采集 README，未训练）。