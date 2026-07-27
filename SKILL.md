---
name: white-analytics-skill
description: Maintain, audit, extend, document, and safely operate the full White workspace under D:\專案, including Node/Express/SQLite sites, Python/FastAPI MLB/NBA analytics, LINE services, attendance, scheduling, dispatch, short URL, forum, ledger/Electron, shopping cart, official site, Cloudflare tunnel scripts, DeepSeek learning, admin tools, UI fixes, service startup/shutdown, GitHub publishing, and handoff documentation. Use when working on any White project folder, cross-project service operation, database-backed web app, analytics model logic, AI learning workflow, deployment check, or project Skill packaging.
---

# White Project Ops

## Operating Stance

Treat `D:\專案` as a multi-project production workspace, not a single MLB repository. Start by locating the exact project folder, reading its local README/handoff notes when present, and separating user-visible behavior from service, database, AI, and documentation changes.

Be direct when a request is unsafe or logically weak. Preserve data, secrets, and historical records. Prefer small verified changes over broad rewrites.

Before edits:

1. Confirm the active root and target project folder.
2. Inspect the local structure with `rg --files`, `Get-ChildItem`, and package/framework files.
3. Read project-specific handoff or README files before changing logic.
4. Identify whether the task affects UI, backend routes, database, auth, AI, desktop packaging, service scripts, or docs.
5. Never publish `.env`, databases, WAL/SHM files, logs, credentials, or private screenshots.

After edits:

1. Run the smallest useful validation for the touched stack.
2. Check syntax before restarting services.
3. Update handoff/function docs for major behavior changes.
4. Report completed code, documentation-only changes, and remaining TODOs separately.

## Workspace Map

Load `references/workspace-projects.md` when you need the project list or domain map.

| Folder | Main capability | Typical stack |
| --- | --- | --- |
| `MLB` | MLB/NBA win-rate analytics, DeepSeek learning, admin tools, desktop build | Python, FastAPI, SQLite, HTML/CSS/JS |
| `LINE` | LINE/date logging service | Node, Express, EJS, better-sqlite3 |
| `打卡` | Attendance and clock-in system | Node, Express, SQLite, Excel export |
| `排班` | Scheduling system | Node, Express, EJS, SQLite |
| `派班` | Dispatch guide / dispatch UI | Node, Express, sql.js, static frontend |
| `短網址` | Short URL / redirect service | Node, Express, SQLite |
| `論壇` | Forum/community site | Node, Express, EJS, sessions, SQLite |
| `記帳` | Ledger desktop app | Electron, better-sqlite3, xlsx |
| `購物車` | Order/cart system | Node, Express, EJS, SQLite |
| `官網` | Official/coupon site | Node, Express, SQLite, security middleware |
| `安鑫` | Management web app | Node, Express, EJS, SQLite |
| `凌新` | Computer store/service site | Node server |
| `問題回報` | Work portal / issue reporting | Node, Express, Socket.IO, SQLite |
| `文本` | Care text generator / Vite frontend | Vite |

Top-level `D:\專案` scripts start/stop multiple services and Cloudflare tunnel. Treat them as operational controls and inspect process command lines before killing anything.

## Function Annotations

| Skill area | Purpose | Guardrail |
| --- | --- | --- |
| Project discovery | Identify the exact app, stack, entrypoint, and data files | Do not assume all folders are MLB |
| Node/Express apps | Maintain routes, EJS/static UI, sessions, uploads, SQLite access | Do not print secrets or raw user records |
| FastAPI analytics | Maintain MLB/NBA model, DeepSeek, stats, live score, admin tools | Preserve pregame snapshot rules |
| SQLite systems | Inspect schema/counts, migrations, WAL mode, backups | Avoid destructive migration without backup |
| UI refinement | Fix layout, light luxury style, responsive states, buttons | Preserve existing functions unless asked |
| Auth/admin | Highest-role controls, maintenance mode, account tools | UI hiding is not authorization |
| DeepSeek/AI | Learning queue, token ledger, model routing, safety gates | AI observes and explains before it controls |
| Desktop apps | Electron or packaged desktop sync with stable web behavior | Update desktop after web behavior is verified |
| Service ops | Start/stop wrappers, Cloudflare tunnel, port checks | Stop wrappers and children, not unrelated apps |
| GitHub/Skill publishing | Publish sanitized Skill docs/scripts | Never commit `.env`, DBs, keys, logs, builds |

## Core Workflow

1. **Context pass**
   - For any `D:\專案\MLB` task, read `交接維護檔.txt`, `網站功能總覽.txt`, and `網站功能邏輯整理.txt`.
   - For other folders, read local `README*`, `package.json`, `.env.example`, and obvious docs.
   - For full-workspace tasks, read `references/workspace-projects.md`.

2. **Choose the reference**
   - MLB model/snapshots: `references/model-and-snapshots.md`
   - DeepSeek/AI learning: `references/deepseek-and-ai.md`
   - Full workspace map: `references/workspace-projects.md`
   - Node/SQLite apps: `references/web-node-sqlite.md`
   - Service start/stop/deploy: `references/service-operations.md`
   - Validation: `references/validation.md`

3. **Implement conservatively**
   - Follow the local app's existing style.
   - Keep model logic, AI learning, safety gates, and UI reporting separated.
   - Use structured APIs/parsers over ad hoc string edits where practical.
   - Do not rewrite unrelated projects while fixing one project.

4. **Validate by stack**
   - Python/FastAPI: `python -m compileall -q backend\app`, project verify scripts.
   - Node/Express: `npm run` scripts when available, or `node --check` on touched JS.
   - Vite/frontend: build or syntax checks when dependencies exist.
   - Electron: check `package.json` scripts before packaging.
   - Services: check ports/process command lines after restart.
   - Skill itself: run `quick_validate.py` on the skill folder.

5. **Document**
   - MLB major changes: update `交接維護檔.txt`, `網站功能總覽.txt`, and `網站功能邏輯整理.txt` as appropriate.
   - Other projects: update the local README/handoff file if one exists, or add a short maintenance note only when useful.
   - Public Skill changes: update README files in English, Traditional Chinese, and Simplified Chinese.

## Hard Rules

- Use `D:\專案` as the workspace root unless the user explicitly selects another root.
- Do not use the legacy MLB path.
- Do not expose `.env`, API keys, admin passwords, SQLite files, WAL/SHM files, logs, or private data.
- Do not treat one bad model day as proof that an entire analytics model is broken.
- Do not let DeepSeek directly promote recommendations until sample gates, review, and rollback exist.
- Do not kill broad process names without checking command lines and listener ports.
- For GitHub, publish only sanitized Skill docs/scripts and public-safe references.

## Useful Commands

```powershell
# Full workspace safe summary
python D:\專案\MLB\skills\mlb-winrate-ops\scripts\project_health.py D:\專案

# MLB backend checks
python -m compileall -q backend\app
python backend\scripts\verify_backend.py
backend\scripts\check_server.cmd

# JavaScript syntax checks
node --check path\to\file.js

# Find project files quickly
rg --files D:\專案

# Validate this Skill
$env:PYTHONUTF8='1'
python C:\Users\N\.codex\skills\.system\skill-creator\scripts\quick_validate.py D:\專案\MLB\skills\mlb-winrate-ops
```
