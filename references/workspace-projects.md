# White Workspace Projects

Use this file when the request mentions `D:\專案`, multiple projects, one-click startup/shutdown, GitHub Skill packaging, or a folder outside `MLB`.

## Root

Canonical workspace root:

```text
D:\專案
```

Do not assume `MLB` is the only project. Confirm the folder first.

## Project Inventory

| Folder | Purpose | Stack clues | First checks |
| --- | --- | --- | --- |
| `LINE` | LINE/date logging service | Node, Express, EJS, better-sqlite3 | `package.json`, `.env.example`, `server.js` |
| `MLB` | MLB/NBA win-rate analysis, DeepSeek learning, admin/desktop tools | Python, FastAPI, SQLite, frontend HTML/CSS/JS | `交接維護檔.txt`, backend scripts, logic docs |
| `文本` | Care text generator / frontend utility | Vite | `package.json`, Vite scripts |
| `打卡` | Attendance/clock-in web app | Node, Express, SQLite, Excel export | `package.json`, `server.js`, auth/session files |
| `安鑫` | Management web app | Node, Express, EJS, SQLite | `package.json`, migrations, DB presence |
| `官網` | Official/coupon site | Node, Express, SQLite, security middleware | nested `coupon-app\package.json` |
| `派班` | Dispatch guide / dispatch web UI | Node, Express, sql.js, static frontend | `server.js`, `front.html`, `front.js` |
| `凌新` | Computer store/service site | Node server | `package.json`, `server.js` |
| `記帳` | Ledger desktop app | Electron, better-sqlite3, xlsx | `package.json`, `main.js`, `preload.js` |
| `問題回報` | Work portal / issue reporting | Node, Express, Socket.IO, SQLite | `WEB\package.json` |
| `排班` | Scheduling web app | Node, Express, EJS, SQLite | `package.json`, `README.txt`, DB presence |
| `短網址` | Short URL redirect service | Node, Express, SQLite | `package.json`, `.env.example`, `server.js` |
| `論壇` | Forum/community site | Node, Express, EJS, session, upload | `package.json`, `server.js`, README |
| `購物車` | Order/cart system | Node, Express, EJS, SQLite | nested `kiss\package.json` |

## Top-Level Operations

The workspace contains one-click scripts:

- `start_all_projects.cmd`
- `start_all_projects.ps1`
- `stop_all_projects.cmd`
- `stop_all_projects.ps1`
- `start_cloudflared_tunnel.cmd`
- `start_cloudflared_tunnel_hidden.vbs`
- Chinese one-click start/stop scripts

Before stopping services, inspect command lines and listener ports. Stop wrappers/watchers and their children together.

## Public Skill Scope

The public GitHub Skill should describe procedures, project maps, and safe helper scripts only. It must not include:

- `.env`
- real API keys
- passwords
- SQLite databases or backups
- WAL/SHM files
- logs
- screenshots containing private state
- build output

