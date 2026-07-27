# Project Map

Use this reference when locating the main parts of an MLB/NBA win-rate analysis project.

## Expected Stack

- Backend: Python + FastAPI.
- Database: SQLite, usually WAL mode.
- Frontend: HTML templates, CSS, vanilla JavaScript.
- Desktop: Python + pywebview + PyInstaller.
- AI learning: DeepSeek API integration with local queue and token ledger.

## Important Local Files

- `交接維護檔.txt`: first-read handoff and operational history.
- `網站功能總覽.txt`: user/admin feature inventory.
- `網站功能邏輯整理.txt`: model, snapshot, stats, and AI logic.
- `mlb_analysis.sqlite3`: local database. Do not publish.

## Backend Areas

- `backend/app/services/model.py`: probability, confidence, EV/Edge, grades.
- `backend/app/services/model_config.py`: model weights and thresholds.
- `backend/app/services/orchestration.py`: joins data sources, model, odds, safety gate, response payloads.
- `backend/app/services/background_tasks.py`: cache/background analysis flow.
- `backend/app/services/adaptive_engine.py`: local intelligent engine and sample gates.
- `backend/app/services/deepseek_settings.py`: DeepSeek settings, status, billing, completeness.
- `backend/app/services/deepseek_learning.py`: learning cases, API calls, token accounting.
- `backend/app/routers/admin_stats.py`: admin stats, maintenance, DeepSeek admin APIs.
- `backend/app/routers/auth.py`: login/current user behavior.

## Frontend Areas

- `backend/app/templates/index.html`: main MLB page.
- `backend/app/static/js/index.js`: main MLB interactions.
- `backend/app/static/css/index.css`: main MLB styling.
- `backend/app/templates/deepseek.html`: DeepSeek management page.
- `backend/app/static/js/deepseek.js`: DeepSeek management interactions.
- `backend/app/static/css/deepseek.css`: DeepSeek management styling.
- `backend/app/templates/account.html` and `account.js/css`: account/admin page.
- `backend/app/templates/schedule.html`, `live_score.html`, `schedule.js`: live scores and schedule surfaces.

## Desktop Areas

- `desktop_app/`: pywebview app and packaging files.
- Desktop updates should follow web stabilization, not lead model changes.

## Sensitive Files Not For GitHub

- `.env`, API keys, production credentials.
- `*.sqlite3`, `*.sqlite3-wal`, `*.sqlite3-shm`.
- Generated desktop builds, logs, cache folders, screenshots with private accounts.
