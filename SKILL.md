---
name: white-analytics-skill
description: Maintain, audit, and extend a Python/FastAPI MLB/NBA win-rate analysis project with SQLite, frontend HTML/CSS/JS, DeepSeek learning, snapshot locking, recommendation safety gates, admin-only tools, desktop packaging, and verification workflows. Use when working on this project or a similar sports prediction site, especially for model logic, high-confidence recommendations, DeepSeek/API learning, live scores, maintenance mode, stats, deployment checks, or handoff documentation.
---

# MLB Winrate Ops

## Operating Stance

Treat this as an operations and model-safety skill for a sports analytics web app, not a betting oracle. Challenge unsafe or statistically weak changes. Keep the main model, AI learning layer, and recommendation safety layer separated.

Before edits:

1. Confirm the active project root and avoid legacy paths.
2. Read the project handoff file and current logic notes.
3. Identify whether the request affects model logic, AI learning, UI, auth/admin, desktop packaging, or docs.
4. Preserve pregame snapshot integrity.

After edits:

1. Run the smallest useful validation set.
2. Update the handoff/logic documentation for major behavior changes.
3. Report what changed, what was verified, and what remains intentionally untouched.

## Function Annotations

| Function area | Purpose | Key guardrail |
| --- | --- | --- |
| Main model | Compute MLB/NBA probability, Edge, EV, confidence, and bet grade | Do not tune blindly from one bad day |
| Snapshot locking | Preserve the last valid pregame analysis | Never overwrite with in-game or postgame data |
| Recommendation safety gate | Downgrade risky high-confidence bettable picks | Prefer fewer recommendations over thin false confidence |
| DeepSeek learning | Do postgame attribution, bias labels, token accounting | Do not directly modify recommendations |
| Adaptive engine | Future local correction based on completed samples | Enable only after sample gates and rollback rules |
| Admin tools | Manage accounts, maintenance mode, stats, DeepSeek settings | Highest privilege only for sensitive controls |
| Live scores | Display inning scores and current offense/defense hints | Treat scores as status data, not model re-analysis |
| Desktop app | Mirror stable web behavior into pywebview/PyInstaller | Update after web version stabilizes |
| Documentation | Preserve handoff continuity across conversations | Document completed code versus planned work |

## Core Workflow

1. **Context pass**
   - Read `交接維護檔.txt` first.
   - Read `網站功能總覽.txt` for feature-level scope.
   - Read `網站功能邏輯整理.txt` for model and data-flow rules.
   - For detailed guidance, load only the relevant reference file:
     - `references/project-map.md`
     - `references/model-and-snapshots.md`
     - `references/deepseek-and-ai.md`
     - `references/validation.md`

2. **Risk classification**
   - Model/statistics change: inspect `backend/app/services/model.py`, `model_config.py`, `orchestration.py`, `adaptive_engine.py`, and stats services together.
   - DeepSeek change: inspect `deepseek_settings.py`, `deepseek_learning.py`, admin routes, `/deepseek` template, and `deepseek.js`.
   - UI change: inspect templates plus matching CSS/JS; verify with syntax checks.
   - Auth/admin change: inspect auth dependencies and role checks; confirm non-admin hiding is not the only protection.

3. **Implementation**
   - Keep edits scoped.
   - Do not let DeepSeek or adaptive logic directly raise confidence or promote avoid picks.
   - For high-confidence recommendation issues, prefer safety-gate or reporting changes before model weight changes.
   - Avoid deleting or rewriting locked historical snapshots.

4. **Validation**
   - Run `python -m compileall -q backend\app`.
   - Run `python backend\scripts\verify_backend.py`.
   - Run JS syntax checks for touched frontend files.
   - Run `backend\scripts\check_server.cmd` when service state matters.
   - Use `scripts/project_health.py` from this skill for a quick static readiness snapshot.

5. **Documentation**
   - Update `交接維護檔.txt` for major behavior, model, DeepSeek, admin, service, or deployment changes.
   - Update `網站功能總覽.txt` for user/admin-facing feature changes.
   - Update `網站功能邏輯整理.txt` for model, data, snapshot, AI, or statistics logic changes.

## Hard Rules

- Use the current project path; do not fall back to old paths.
- Do not publish API keys, passwords, SQLite database files, WAL files, local logs, or user records.
- Do not recalculate postgame analysis as if it were the pregame recommendation.
- Do not treat one bad day as proof the whole model is broken.
- Do not let AI learning directly control the steering wheel until sample gates, review, and rollback exist.
- For GitHub, publish the skill folder and sanitized docs/scripts only.

## Useful Commands

```powershell
python -m compileall -q backend\app
python backend\scripts\verify_backend.py
node --check backend\app\static\js\index.js
node --check backend\app\static\js\deepseek.js
backend\scripts\check_server.cmd
python skills\mlb-winrate-ops\scripts\project_health.py .
```
