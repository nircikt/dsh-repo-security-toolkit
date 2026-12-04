# darbra/sign

## 元数据
- **仓库**: darbra/sign
- **区间**: batch-03 第 87 个（84–125）
- **来源**: https://raw.githubusercontent.com/darbra/sign/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- 安卓 App 逆向：破解 App 的 `sign` 等签名/校验参数（中文 README，标题「逆向app的sign等参数破解」）。
- 提供已破解案例清单：多个中文 App 的 package 名、显示名与版本，例如：
  | package | display | version |
  |---|---|---|
  | com.h-br.b-n | B-聘 | 8.060 |
  | com.luck-.l-t | 瑞-咖啡 | 4.4.0 |
  | com.l-a.beik- | 贝壳-房 | 2.31.0 |
  | com.m-i.mjw-ather | 墨-天气 | 8.0206.02 |
  | com.r-tong.h-r | 海-航空 | 8.1.1 |
- 定位：逆向学习案例/思路记录，展示对 sign 参数生成逻辑的破解方法（具体技术细节在代码与案例中，README 未展开）。
- 作者联系方式：darbra，QQ 1295288938。

## 用法
- 按仓库源码与案例清单查阅各 App 的 sign 破解实现；对目标 App 参照同款逆向流程定位校验函数、还原签名参数。
- 具体命令与脚本需阅读仓库内对应案例代码。

## 限制
- README 极简，仅说明用途与案例表；无安装/构建说明、无许可证声明。
- 案例均为第三方 App，仅用于逆向学习交流，作者声明勿用于非法用途。
- 无验证数据，具体 sign 算法恢复依赖目标 App 更新，可能失效。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未深入分析源码，未实测。
