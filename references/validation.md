# Validation Guide

Use this reference after edits or before shipping.

## Minimum Backend Checks

```powershell
python -m compileall -q backend\app
python backend\scripts\verify_backend.py
backend\scripts\check_server.cmd
```

## Frontend Checks

Run `node --check` for every touched JavaScript file:

```powershell
node --check backend\app\static\js\index.js
node --check backend\app\static\js\deepseek.js
node --check backend\app\static\js\schedule.js
```

## DeepSeek Checks

- Confirm `/api/admin/deepseek` returns current settings.
- Confirm API key is masked in frontend payloads.
- Confirm billing refresh uses provider balance endpoint and does not expose the key.
- Confirm learning queue does not include pending/in-game cases.
- Confirm token ledger records model and token counts.

## Model Checks

- Inspect at least one recent bad date and one normal date.
- Compare high-confidence, bettable, avoid, and safety-gate groups.
- Confirm locked snapshots are not rewritten.
- If testing a rule against old dates, remember cached locked classifications may intentionally remain unchanged.

## Documentation Checks

Update:

- `交接維護檔.txt` for major implementation or operational changes.
- `網站功能總覽.txt` for user/admin-facing features.
- `網站功能邏輯整理.txt` for model/data/AI logic.

## GitHub Safety Check

Before publishing:

- Exclude SQLite DB files, WAL/SHM files, API keys, credentials, logs, local screenshots, and built EXEs.
- Keep the skill self-contained and free of private operational secrets.
