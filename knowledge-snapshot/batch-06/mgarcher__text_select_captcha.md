# mgarcher/text_select_captcha

- 来源: https://github.com/MgArcher/Text_select_captcha
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 11. 批量注册 · 验证码

## 能力
点击选择文字验证码识别系统（v8）。本次更新是推理结构重写：把早期 Siamese 孪生网络逐对比对换成「提示字 ↔ 场景字」直接匹配 + 全局最优分配。三层架构：YOLO 检测器（3 类 target/title/char，640×640 letterbox）→ encoder（MobileNetV4-conv-small + 多尺度 GeM，4 通道 RGB+Sobel，256-d L2 embedding）→ assign（N×M 余弦矩阵全局最优一一分配，N≤6 穷举）。不做分类头，靠字形相似度，新字/生僻字可识别。单张端到端 60~90ms（CPU）；geetest_click 100 张评测准确率 99.0%（2 字/3 字 100%，4 字 96.4%）；encoder 仅 7.7MB、检测器 9.8MB，纯 ONNX Runtime，权重随仓库分发。低置信拒识 margin（top1−top2 余弦差均值，<0.15 建议重试）。RESTful API：/health、/api/v1/schemes、/api/v1/identify、/api/v1/show、/api/v1/upload。推理层 `src/` 与 Web 层 `app/` 物理隔离（tests/test_layout.py 钉死）。训练代码（PyTorch+timm）在 captcha_next/。附 bilbil.py：playwright 写的 B 站登录脚本含极验点选自动处理（退出码 2 = 验证码点对但密码错，可用于验证识别准确率）。

## 用法
- 环境: Python 3.9+，`pip install -r requirements.txt`，无需 PyTorch/CUDA
- 命令行: `python demo.py`；`--image/--show/--detect/--json`
- 推理层: `from src import V8Pipeline; pipe.predict("docs/res.jpg")` → plan.boxes/points/scores/margin/to_dict()
- 服务: `python service.py`（默认 0.0.0.0:8000）或 `uvicorn app.main:app`；`--eager` 预热
- 请求: `{"dataType": 2, "imageSource": "<base64>"}` → 返回 boxes/points/scores/margin/timings_ms；HTTP 恒 200，业务码在 body
- B 站示例: `python bilbil.py -u <账号> -p <密码> --retries 3`
- 测试: `pytest -q`；评测: `python tools/eval_geetest.py --breakdown`

## 限制
- README 免责声明：仅供学术研究和学习交流，不得用于非法用途。
- 对文字点选类验证码有效；v7 实现已移除（仅存 git 历史）。
- 极验等平台会迭代，需持续维护训练数据。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未运行。README 含大量可复现实测数据（评测 99/100、耗时分布）。