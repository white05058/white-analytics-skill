# White Analytics Skill

[繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md)

This is a Codex Skill for safely operating the full White project workspace under `D:\專案`.

It covers the MLB/NBA analytics system, LINE service, attendance, scheduling, dispatch, short URL, forum, ledger/Electron app, shopping cart, official site, issue reporting, Node/Express/SQLite apps, DeepSeek learning, service scripts, and GitHub-ready Skill documentation.

## What This Skill Does

- Finds the correct project folder before editing.
- Reads handoff, README, package, and logic files before changing behavior.
- Maintains Python/FastAPI analytics and Node/Express/SQLite web apps.
- Protects `.env`, API keys, admin passwords, SQLite DB contents, logs, and private screenshots.
- Guides DeepSeek learning and model-safety work without letting AI blindly overwrite the main model.
- Supports service start/stop checks, Cloudflare tunnel operations, desktop/Electron packaging, UI fixes, and GitHub Skill publishing.
- Provides a safe health script that reports metadata only.

## Covered Project Areas

| Area | Examples |
| --- | --- |
| Analytics | MLB/NBA win rate, DeepSeek learning, snapshots, recommendation safety |
| Web apps | LINE, attendance, scheduling, dispatch, short URL, forum, official site, cart |
| Desktop | Ledger/Electron, MLB desktop sync |
| Data | SQLite schema checks, migrations, backup-aware changes |
| Ops | One-click startup/shutdown, Cloudflare tunnel, port/process checks |
| Publishing | Sanitized Skill docs and helper scripts for GitHub |

## Install

Clone this repository into your Codex skills folder:

```powershell
git clone https://github.com/white05058/white-analytics-skill.git "$env:USERPROFILE\.codex\skills\white-analytics-skill"
```

Expected structure:

```text
.codex
└─ skills
   └─ white-analytics-skill
      ├─ SKILL.md
      ├─ agents
      ├─ references
      └─ scripts
```

## Usage

Ask Codex to use the Skill:

```text
Use $white-analytics-skill to inspect my D:\專案 workspace and safely update the target project.
```

Example tasks:

- Check why a Node/SQLite site is slow.
- Fix a UI layout without changing business logic.
- Audit MLB/NBA model safety and DeepSeek learning gates.
- Add an admin-only control and verify backend authorization.
- Package public-safe Skill documentation for GitHub.
- Stop or restart services without killing unrelated processes.

## Included Files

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

## Health Check

Run:

```powershell
python .\scripts\project_health.py "D:\專案"
```

The script reports safe metadata:

- Project folders.
- Package names and script names.
- Whether `.env` or DB files exist, without printing contents.
- Top-level startup/shutdown scripts.
- MLB-specific important files when run against `D:\專案\MLB`.

## Safety

Do not publish:

- `.env`
- API keys
- admin passwords
- SQLite database files
- `*.db-wal`, `*.db-shm`, `*.sqlite3-wal`, `*.sqlite3-shm`
- logs
- private screenshots
- build/dist output

This Skill is an operations, maintenance, and AI-assistance guide. It is not financial advice and does not guarantee prediction or betting results.
