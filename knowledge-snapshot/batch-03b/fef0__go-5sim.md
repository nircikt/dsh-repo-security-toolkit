# fef0/go-5sim

## 元数据
- **仓库**: fef0/go-5sim
- **区间**: batch-03b 第 123 个（105–125）
- **来源**: https://raw.githubusercontent.com/fef0/go-5sim/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:09+08:00（Asia/Singapore）
- **许可证**: Apache-2.0（badge 显示）

## 能力
- **纯 Golang** 的 5sim.net API 包装库，无额外第三方依赖。
- 覆盖 5sim API（购号、收码、取消、余额等按官方 API 文档映射），GoDoc 提供完整参考。
- 供自动化批量注册流程在 Go 项目中直接调用虚拟号码接码服务。

## 用法
- 安装：`go get https://github.com/Fef0/go-5sim`。
- 详细用法参考仓库 examples 目录与 GoDoc（godoc.org/github.com/Fef0/go-5sim/fivesim）。
- API 凭据与调用走 5sim.net 官方 API 文档（5sim.net/docs/api_en.txt）。

## 限制
- README 极简，无使用示例代码内嵌，需读 examples/GoDoc。
- 测试基线为 go 1.15.1，较老；对最新 Go 版本未在 README 中声明验证。
- 非官方库，与 5sim.net 无直接关联，API 变更可能导致失效。
- 强依赖付费接码服务 5sim.net 的余额与号码可用性。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
