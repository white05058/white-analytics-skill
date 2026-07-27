# White Analytics Skill

[繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md)

Codex skill for sports analytics, AI learning, and win-rate system operations.

This skill is designed for maintaining an MLB/NBA win-rate analysis project built with Python, FastAPI, SQLite, frontend HTML/CSS/JavaScript, DeepSeek learning, recommendation safety gates, and desktop packaging.

## What This Skill Does

- Reads and follows project handoff documents before making changes.
- Helps audit MLB/NBA prediction logic, confidence levels, Edge, EV, and bet-grade rules.
- Protects pregame snapshot integrity so postgame data does not rewrite historical recommendations.
- Guides DeepSeek learning integration without allowing AI to directly overwrite the main model.
- Documents high-confidence and bettable recommendation safety rules.
- Provides validation workflows for backend, frontend JavaScript, DeepSeek, and service health.
- Includes a safe project health script that checks key files and database counts without exposing secrets.

## Main Skill Capabilities

| Area | Capability |
| --- | --- |
| Main model | Inspect probability, confidence, Edge, EV, and recommendation logic |
| Snapshot locking | Preserve the final pregame analysis snapshot |
| Safety gate | Downgrade risky high-confidence bettable picks |
| DeepSeek learning | Track postgame attribution, bias types, model usage, and token costs |
| Adaptive engine | Keep local correction gated by sample size, stability, and rollback rules |
| Admin tools | Maintain highest-permission controls, maintenance mode, and DeepSeek settings |
| Live scores | Keep score updates separate from prediction recalculation |
| Desktop app | Synchronize desktop behavior after web changes stabilize |
| Documentation | Keep handoff, feature overview, and logic notes aligned |

## Install

Clone this repository into your Codex skills folder:

```powershell
git clone https://github.com/white05058/white-analytics-skill.git "$env:USERPROFILE\.codex\skills\white-analytics-skill"
```

The expected structure is:

```text
.codex
└─ skills
   └─ white-analytics-skill
      ├─ SKILL.md
      ├─ agents
      ├─ references
      └─ scripts
```

## How To Use

Ask Codex to use the skill:

```text
Use $white-analytics-skill to inspect my MLB/NBA win-rate analysis project and verify the model safety rules.
```

Example tasks:

- Check why high-confidence recommendations underperformed.
- Review DeepSeek learning and token accounting logic.
- Verify that postgame analysis does not overwrite pregame snapshots.
- Add an admin-only button or setting safely.
- Run a project health check before deployment.

## Included Files

```text
SKILL.md
agents/openai.yaml
references/deepseek-and-ai.md
references/model-and-snapshots.md
references/project-map.md
references/validation.md
scripts/project_health.py
```

## Health Check Script

Run:

```powershell
python .\scripts\project_health.py "D:\專案\MLB"
```

The script prints a safe project snapshot:

- important file presence
- SQLite journal mode
- selected table counts
- recommended validation commands

It does not print API keys, passwords, or user secrets.

## Safety Notes

Do not publish:

- `.env`
- API keys
- admin passwords
- SQLite database files
- `*.sqlite3-wal`
- `*.sqlite3-shm`
- logs
- private screenshots
- build/dist outputs

This skill is an operations and model-safety assistant. It does not guarantee betting results and should not be treated as financial advice.
