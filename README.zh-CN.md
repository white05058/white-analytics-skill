# White Analytics Skill

[English](README.md) | [繁體中文](README.zh-TW.md)

这是一个用于安全维护整个 `D:\專案` 工作区的 Codex Skill。

它不只服务 MLB。它覆盖 MLB/NBA 胜率分析、LINE 服务、打卡、排班、派班、短网址、论坛、记账桌面版、购物车、官网、问题回报、Node/Express/SQLite 网站、DeepSeek 学习、服务启停脚本，以及可公开上传 GitHub 的 Skill 文档。

## 这个 Skill 能做什么

- 修改前先确认真正要处理的项目文件夹。
- 协助读取交接文件、README、package.json、功能逻辑文件。
- 维护 Python/FastAPI 分析系统与 Node/Express/SQLite 网站。
- 保护 `.env`、API Key、管理员密码、SQLite 数据内容、logs、私人截图。
- 指引 DeepSeek 学习与模型安全，不让 AI 未经样本门槛直接覆盖主模型。
- 支持服务启动/关闭、Cloudflare tunnel、桌面版/Electron、UI 修正、GitHub Skill 发布。
- 内置安全健康检查脚本，只输出元信息，不输出机密。

## 覆盖范围

| 区域 | 示例 |
| --- | --- |
| 分析系统 | MLB/NBA 胜率、DeepSeek 学习、快照、安全闸 |
| 网站系统 | LINE、打卡、排班、派班、短网址、论坛、官网、购物车 |
| 桌面版 | 记账 Electron、MLB 桌面版同步 |
| 数据库 | SQLite 结构检查、迁移、备份安全 |
| 运维 | 一键启停、Cloudflare tunnel、port/process 检查 |
| 发布 | 可公开的 Skill 文档与安全脚本 |

## 安装方式

把 repository clone 到 Codex skills 文件夹：

```powershell
git clone https://github.com/white05058/white-analytics-skill.git "$env:USERPROFILE\.codex\skills\white-analytics-skill"
```

预期结构：

```text
.codex
└─ skills
   └─ white-analytics-skill
      ├─ SKILL.md
      ├─ agents
      ├─ references
      └─ scripts
```

## 使用方式

请 Codex 使用这个 Skill：

```text
Use $white-analytics-skill to inspect my D:\專案 workspace and safely update the target project.
```

示例任务：

- 检查某个 Node/SQLite 网站为什么变慢。
- 修正 UI 断版，但不改动功能逻辑。
- 检查 MLB/NBA 模型安全与 DeepSeek 学习门槛。
- 新增最高权限按钮并验证后端权限。
- 整理可公开上传 GitHub 的 Skill 文档。
- 启动或关闭服务，同时避免误杀其他程序。

## 内含文件

```text
SKILL.md
agents/openai.yaml
references/workspace-projects.md
references/web-node-sqlite.md
references/service-operations.md
references/deepseek-and-ai.md
references/model-and-snapshots.md
references/project-map.md
references/validation.md
scripts/project_health.py
```

## 健康检查脚本

执行：

```powershell
python .\scripts\project_health.py "D:\專案"
```

脚本会输出安全信息：

- 项目文件夹。
- package 名称与 scripts 名称。
- `.env` 或数据库文件是否存在，但不输出内容。
- 根目录一键启停脚本。
- 如果针对 `D:\專案\MLB` 执行，会输出 MLB 项目关键文件状态。

## 安全提醒

不要公开：

- `.env`
- API Key
- 管理员密码
- SQLite 数据库文件
- `*.db-wal`、`*.db-shm`、`*.sqlite3-wal`、`*.sqlite3-shm`
- logs
- 私人截图
- build/dist 输出

这个 Skill 是运维、开发、AI 辅助与交接工具，不保证预测或投注结果，也不是财务建议。
