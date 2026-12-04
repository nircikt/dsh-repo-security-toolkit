# ahmedmani/px_mobile_solver

- 来源 URL: https://github.com/ahmedmani/px_mobile_solver
- 采集方式: web_fetch https://raw.githubusercontent.com/ahmedmani/px_mobile_solver/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: PX（PerimeterX）移动端求解器。通过伪装合法设备——模拟 Android TLS 指纹、设备信息，并求解 PX 的 proof of work，生成 `X-PX-ORIGINAL-TOKEN` 头；该头随请求发往 textnow 服务器，PX 判定合法则放行、不弹验证码。
- 用法要点: 构造请求时附带生成的 X-PX-ORIGINAL-TOKEN 头，配合一致 TLS 指纹与设备信息访问目标（textnow）接口；需实现/移植 PX 的 PoW 与指纹伪装逻辑。
- 限制: README 极简（仅一段描述），无构建/使用细节；针对特定 PX 版本与 textnow，可能随 PX 更新失效。
- 验证状态: ok（README 完整抓取，内容较短）