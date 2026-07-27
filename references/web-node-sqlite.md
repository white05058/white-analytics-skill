# Node, Express, SQLite Project Guide

Use this reference for `LINE`, `打卡`, `排班`, `派班`, `短網址`, `論壇`, `安鑫`, `官網`, `問題回報`, `購物車`, and similar projects.

## First Pass

1. Read `package.json`.
2. Identify entrypoint from `scripts.start`, commonly `server.js`.
3. Read `.env.example` instead of `.env`.
4. Check whether SQLite uses `better-sqlite3`, `sqlite3`, `connect-sqlite3`, or `sql.js`.
5. Inspect views/static files only for the touched page.

## Common Stacks

- Express routes in `server.js`, `app.js`, or route folders.
- EJS templates for server-rendered pages.
- Static frontend files in `public`, root HTML/CSS/JS, or `views`.
- SQLite DB files in root or `data` folders.
- Uploads handled by `multer`.
- Sessions handled by `express-session` and sometimes `connect-sqlite3`.

## Safety Rules

- Do not print `.env` values.
- Do not dump user tables.
- Before migrations, create or confirm backups.
- For UI-only changes, avoid database edits.
- For auth/admin changes, enforce backend authorization, not just hidden buttons.

## Validation

Use available scripts first:

```powershell
npm run start
npm run build
npm run audit:prod
```

For syntax-only checks:

```powershell
node --check server.js
node --check public\app.js
```

If dependencies are missing, report that validation was limited instead of guessing.

