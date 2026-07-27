# White Analytics Skill

[English](README.md) | [繁體中文](README.zh-TW.md)

这是一个用于体育数据分析、AI 学习与胜率系统维护的 Codex Skill。

本 Skill 适合维护由 Python、FastAPI、SQLite、前端 HTML/CSS/JavaScript、DeepSeek 学习、推荐安全闸与桌面版打包组成的 MLB/NBA 胜率分析项目。

## 这个 Skill 能做什么

- 修改前先读取项目交接文件，避免重复踩坑。
- 协助检查 MLB/NBA 预测逻辑、信心等级、Edge、EV 与投注等级规则。
- 保护开赛前分析快照，避免赛后数据覆盖历史推荐。
- 指引 DeepSeek 学习整合，但不让 AI 直接覆盖主模型。
- 记录高信心与可投注推荐的安全闸规则。
- 提供后端、前端 JavaScript、DeepSeek 与服务健康状态的验证流程。
- 内置安全的项目健康检查脚本，只检查关键文件与数据库统计，不输出机密。

## 主要能力

| 区域 | 能力 |
| --- | --- |
| 主模型 | 检查胜率、信心、Edge、EV 与推荐逻辑 |
| 快照锁定 | 保留最后一次开赛前分析快照 |
| 安全闸 | 降级高风险的高信心可投注推荐 |
| DeepSeek 学习 | 追踪赛后归因、偏差类型、模型用量与 Token 成本 |
| 智能引擎 | 以样本数、稳定性与回滚规则限制本地校正 |
| 后台管理 | 维护最高权限控制、维护模式与 DeepSeek 设置 |
| 即时比分 | 将比分更新与预测重算分开处理 |
| 桌面版 | 网页版稳定后同步桌面版行为 |
| 文档交接 | 保持交接文件、功能总览与逻辑整理一致 |

## 安装方式

把这个 repository clone 到你的 Codex skills 文件夹：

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
Use $white-analytics-skill to inspect my MLB/NBA win-rate analysis project and verify the model safety rules.
```

示例任务：

- 检查高信心推荐为什么表现变差。
- 检查 DeepSeek 学习与 Token 记录逻辑。
- 确认赛后分析不会覆盖开赛前快照。
- 安全地新增最高权限专用按钮或设置。
- 部署前执行项目健康检查。

## 内含文件

```text
SKILL.md
agents/openai.yaml
references/deepseek-and-ai.md
references/model-and-snapshots.md
references/project-map.md
references/validation.md
scripts/project_health.py
```

## 健康检查脚本

执行：

```powershell
python .\scripts\project_health.py "D:\專案\MLB"
```

脚本会输出安全的项目快照：

- 重要文件是否存在。
- SQLite journal mode。
- 指定数据表条数。
- 建议验证命令。

它不会输出 API Key、密码或用户机密。

## 安全提醒

不要公开：

- `.env`
- API Key
- 管理员密码
- SQLite 数据库文件
- `*.sqlite3-wal`
- `*.sqlite3-shm`
- logs
- 私人截图
- build/dist 输出

这个 Skill 是系统维护与模型安全辅助工具，不保证投注结果，也不应被视为财务建议。
