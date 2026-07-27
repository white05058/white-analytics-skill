from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path


IMPORTANT_FILES = [
    "交接維護檔.txt",
    "網站功能總覽.txt",
    "網站功能邏輯整理.txt",
    "backend/app/services/model.py",
    "backend/app/services/model_config.py",
    "backend/app/services/orchestration.py",
    "backend/app/services/adaptive_engine.py",
    "backend/app/services/deepseek_settings.py",
    "backend/app/services/deepseek_learning.py",
    "backend/app/static/js/index.js",
    "backend/app/static/js/deepseek.js",
]


def db_summary(root: Path) -> dict[str, object]:
    db_path = root / "mlb_analysis.sqlite3"
    if not db_path.exists():
        return {"exists": False}
    result: dict[str, object] = {"exists": True}
    try:
        conn = sqlite3.connect(db_path)
        try:
            result["journal_mode"] = conn.execute("PRAGMA journal_mode").fetchone()[0]
            tables = [
                "users",
                "analysis_cache",
                "prediction_snapshots",
                "tracked_picks",
                "deepseek_learning_cases",
            ]
            counts = {}
            for table in tables:
                try:
                    counts[table] = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                except sqlite3.Error:
                    counts[table] = None
            result["counts"] = counts
        finally:
            conn.close()
    except sqlite3.Error as exc:
        result["error"] = str(exc)
    return result


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Print a safe MLB win-rate project health snapshot.")
    parser.add_argument("root", nargs="?", default=".", help="Project root path")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    payload = {
        "root": str(root),
        "important_files": {item: (root / item).exists() for item in IMPORTANT_FILES},
        "database": db_summary(root),
        "recommended_checks": [
            "python -m compileall -q backend\\app",
            "python backend\\scripts\\verify_backend.py",
            "backend\\scripts\\check_server.cmd",
        ],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
