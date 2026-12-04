# 知识卡片：yi597/wechatminiappdecrypt

- 来源：https://raw.githubusercontent.com/yi597/wechatminiappdecrypt/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
PC 微信小程序解密与解包工具集，支持 GUI 自动化批量处理。GUI 自动化解密（pywinauto 自动操作 UnpackMiniApp.exe，绕过 wxid 限制）、批量解包、智能识别缓存目录与包版本、详细日志。配套 wxappUnpacker（还原 .js/.json/.wxml/.wxss/.wxs、处理分包/主包）与诊断工具 diagnose.py。

## 用法要点
- 前置：Windows 10/11、Python 3.7+、Node.js 14+、PC 微信已打开过小程序。
- 安装：`pip install pywinauto`；`unpack/wxappUnpacker-master` 下 `npm install`；下载 UnpackMiniApp.exe 放入 `decrypt/`。
- 解密：`python decrypt/auto_decrypt_gui_v2.py --debug`（推荐，重试/动态延迟/截图调试）；诊断 `python decrypt/diagnose.py`。
- 解包：`node unpack/wxappUnpacker-master/wuWxapkg.js <解密文件>` 或 `python unpack/auto_unpack.py`；分包 `-s=主包目录`。
- 用微信开发者工具导入解包目录查看源码。

## 限制
- 许可证 GPL-3.0。
- README 附免责声明：仅供学习研究，勿商用/非法用途，尊重开发者知识产权，勿传播解密源码。
- PC 微信加密机制为 AES-CBC + XOR，依赖 UnpackMiniApp 与微信缓存目录结构，上游变化可能失效。
- 未在本机运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。