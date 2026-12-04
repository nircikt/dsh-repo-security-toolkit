# flyingwr/charlesproxy-keygen

- 来源: https://github.com/flyingwr/charlesproxy-keygen
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/flyingwr/charlesproxy-keygen/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: Charles Proxy 许可证密钥生成器（Python）。利用 Charles Java 源码中的 RC5 算法为指定名称生成有效 license key。
- 用法:
  ```py
  from charles_keygen import generate_key
  license_name = "dummy"
  key = generate_key(license_name)
  print(f"License generated. Name: {license_name} | Key: {key}")
  ```
  输出示例: `License generated. Name: dummy | Key: 800856A2498358FBBC`
- 限制: 仅在 Charles Proxy 4.6.4 / 4.6.5 / 4.6.6 / 4.6.7 上测试通过；其他版本未验证。
- 验证: README 简短，含用法代码与输出样例及测试版本声明，自洽。
- 验证状态: 文档/源码分析