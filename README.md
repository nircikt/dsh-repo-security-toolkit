# dsh-repo-security-toolkit

> **技能名是 `repo-security-toolkit`**（不是仓库名 `dsh-repo-security-toolkit`）。在 DSH 里调用/检索请用技能名；本仓库只是安装包的发布载体。

DeepSeek Harness（DSH）用户级全局技能：**422 个开源安全 / 逆向 / 抓包 / 反代 / 自动化仓库的去重索引 + 选型方法 + 验证流程**。

装到任何一台机器的 DSH 上，所有工作区的新会话都能在技能目录里发现并加载它。

## 包内容

```
dsh-skill/
├── install.py                # 跨平台安装器（Windows/Linux/macOS）
├── install.cmd               # Windows 一键安装
├── install.sh                # Linux/macOS 一键安装
├── skills/
│   └── repo-security-toolkit/
│       ├── SKILL.md          # 技能主文件（frontmatter + 选型/验证流程）
│       ├── resources/
│       │   ├── repo-index.jsonl   # 422 仓库去重索引（repo/status/category/card…）
│       │   ├── categories.md      # 13 个分类导航
│       │   └── workflows.md       # 逆向/抓包/反代/注册流水线
│       └── scripts/
│           ├── repo_harness.py    # 清单解析/元数据采集/校验
│           ├── validate_skill.py  # 技能 schema 自检
│           └── check_coverage.py  # 覆盖率统计
└── knowledge-snapshot/       # 470 张逐仓库知识卡片快照（可选安装）
```

## 安装

### Windows（推荐）

```cmd
git clone https://github.com/nircikt/dsh-repo-security-toolkit.git
cd dsh-repo-security-toolkit
install.cmd
```

或手动指定 Python：

```cmd
python install.py
```

### Linux / macOS

```bash
git clone https://github.com/nircikt/dsh-repo-security-toolkit.git
cd dsh-repo-security-toolkit
chmod +x install.sh
./install.sh
```

### 安装器行为

1. 自动探测技能目录：`$DSH_HOME/skills` → `~/.dsh/skills` → `~/.agents/skills`；都不存在时创建 `~/.dsh/skills`。
2. 安装前校验包完整性（frontmatter、索引行数 = 422、必备文件齐全）。
3. 已有旧版本自动备份为 `repo-security-toolkit.bak`，失败可用 `--uninstall` 回滚。
4. 可选：把 470 张知识卡片快照还原到某个工作区：

```bash
python install.py --with-knowledge /path/to/workspace
```

### 卸载 / 回滚

```bash
python install.py --uninstall
```

## 安装后如何使用

- **自动发现**：重启 DSH 或开新会话，技能目录自动出现 `repo-security-toolkit`。
- **自动触发**：任务涉及逆向选型、抓包工具、反代网关、自动化注册等领域时，会话会自行加载。
- **强制触发**：直接说“用 repo-security-toolkit 查 X”。
- **要 100% 保证**：在工作区 AGENTS.md 加一行“涉及安全工具选型必须先调用 repo-security-toolkit”。

技能加载分三层：目录摘要（自动注入）→ SKILL.md 全文（调用时加载）→ 索引/卡片（按需读取）。

## 数据来源与覆盖

- 主清单：`repo-hunt/README.md`（422 唯一仓库，2026-12 采集）
- 状态分布：415 文档/源码分析 + 1 仅元数据 + 6 不可访问（404/下架，已如实标注）
- 每张卡片含：来源 URL、采集方式、能力、用法要点、限制、验证状态
- 覆盖分类：逆向工具链 60 / 动态插桩 40 / 移动端 36 / 抓包 29 / 破解补丁 30 / 反代中转 75 / 注册基座 24 / 反检测 15 / 接码邮箱 37 / 验证码 20 / 注册机 25 / 代理池 19 / 脱壳反混淆 12

## 验证状态说明（诚实分级）

| 状态 | 含义 |
|---|---|
| 文档/源码分析 | README 全文已采集并提炼，未在本机安装运行 |
| 元数据可用 | 仅仓库元数据（纯文档项目） |
| 不可访问或采集失败 | 404 / 仓库删除 / 要求下架，逐条记录 |

技能内的验证流程规定了升级到“已实测验证”的标准：安装命令 + 退出码 + 关键输出，缺一不算。

## 版本

- v1.0.1（2026-12-04）：仓库改名 dsh-repo-security-toolkit；README 顶部加技能名提示
- v1.0.0（2026-12-04）：422 仓库索引 + 470 卡片快照 + 跨平台安装器 + MIT

## 许可

- 本仓库（安装器、技能主文件、索引整理、卡片文字）：[MIT License](LICENSE)
- 索引中的第三方仓库遵循各自开源许可；引用不改变其许可，详见 LICENSE 末尾的第三方声明
