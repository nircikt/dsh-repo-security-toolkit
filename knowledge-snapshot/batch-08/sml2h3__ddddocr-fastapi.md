# sml2h3/ddddocr-fastapi

- 来源: https://github.com/sml2h3/ddddocr-fastapi
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: 基于 FastAPI + DdddOcr 的高性能 OCR HTTP API 服务。端点：`POST /ocr`（file 或 base64 image，probability/charsets/png_fix）、`POST /slide_match`（target/background 文件或 base64，simple_target）、`POST /detection`；Swagger UI (`/docs`)。
- 用法: Docker `docker build -t ddddocr-api . && docker run -d -p 8000:8000 ddddocr-api`；或 `python app/main.py` / `uvicorn app.main:app --reload`；`curl http://localhost:8000/docs`；多语言调用示例（Python/Node/C#/PHP/Go/易语言）。
- 限制: MIT；生产建议配 HTTPS 与鉴权、放行 8000 端口；target_file/target 与 background_file/background 两组字段不可混用。
- 验证: HTTP 200，README 含端点参数表与多语言示例。