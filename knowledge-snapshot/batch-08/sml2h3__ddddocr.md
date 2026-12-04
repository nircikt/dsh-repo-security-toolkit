# sml2h3/ddddocr

- 来源: https://github.com/sml2h3/ddddocr
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: 通用验证码离线本地识别 SDK（Python）。文字 OCR（数字字母/中文/特殊字符，可选 beta 模型、概率输出、set_ranges 字符范围、颜色过滤、png_fix）、目标检测（det 返回 bbox）、滑块验证码（slide_match 边缘匹配 / slide_comparison 差异比较）、自定义 onnx 模型导入；可选 GPU；内置一键 API 服务（`python -m ddddocr api`，/ocr /det /slide_match /slide_comparison /set_charset_range /health）。
- 用法: `pip install ddddocr`；`ocr=ddddocr.DdddOcr(); ocr.classification(image_bytes)`；`det=ddddocr.DdddOcr(det=True); det.detection(img)`；`slide.slide_match(target, bg)`；API `python -m ddddocr api --port 8000`；Docker 亦支持。
- 限制: MIT；不支持 Windows/Linux 32 位；GPU 需 CUDA + onnxruntime-gpu；初始化只应一次、多线程每线程独立实例；det=True 时 classification 会报错。
- 验证: HTTP 200，README 含参数表、滑块双算法、API 接口与 Docker 说明。