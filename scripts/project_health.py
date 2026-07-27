from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path


SECRET_NAMES = {".env"}
DB_SUFFIXES = {".db", ".sqlite", ".sqlite3"}


MLB_IMPORTANT_FILES = [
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


def safe_file_flags(root: Path) -> dict[str, bool]:
    names = {p.name for p in root.iterdir() if p.is_file()}
    return {
        "package_json": "package.json" in names,
        "readme": any(name.lower().startswith("readme") for name in names),
        "env_example": ".env.example" in names,
        "env_present_not_printed": ".env" in names,
        "python_app": "app.py" in names or (root / "backend").exists(),
    }


def project_summary(path: Path) -> dict[str, object]:
    files = list(path.iterdir()) if path.exists() else []
    package_json = path / "package.json"
    package_name = None
    scripts: list[str] = []
    if package_json.exists():
        try:
            data = json.loads(package_json.read_text(encoding="utf-8"))
            package_name = data.get("name")
            if isinstance(data.get("scripts"), dict):
                scripts = sorted(data["scripts"].keys())
        except Exception as exc:  # keep the health script non-fatal
            package_name = f"unreadable: {exc}"
    sensitive_files = [
        p.name
        for p in files
        if p.is_file() and p.name in SECRET_NAMES
    ]
    db_files = [
        p.name
        for p in files
        if p.is_file() and p.suffix.lower() in DB_SUFFIXES
    ]
    return {
        "path": str(path),
        "exists": path.exists(),
        "flags": safe_file_flags(path) if path.exists() else {},
        "package_name": package_name,
        "npm_scripts": scripts,
        "sensitive_files_present_not_printed": sorted(sensitive_files),
        "database_files_present_not_dumped": sorted(db_files),
        "child_folders": sorted([p.name for p in files if p.is_dir() and p.name not in {"node_modules", ".git"}])[:20],
    }


def db_summary(db_path: Path) -> dict[str, object]:
    if not db_path.exists():
        return {"exists": False}
    result: dict[str, object] = {"exists": True, "path": str(db_path)}
    try:
        conn = sqlite3.connect(db_path)
        try:
            result["journal_mode"] = conn.execute("PRAGMA journal_mode").fetchone()[0]
            tables = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
            result["tables"] = [row[0] for row in tables[:30]]
        finally:
            conn.close()
    except sqlite3.Error as exc:
        result["error"] = str(exc)
    return result


def mlb_summary(root: Path) -> dict[str, object]:
    db_path = root / "mlb_analysis.sqlite3"
    return {
        "important_files": {item: (root / item).exists() for item in MLB_IMPORTANT_FILES},
        "database": db_summary(db_path),
        "recommended_checks": [
            "python -m compileall -q backend\\app",
            "python backend\\scripts\\verify_backend.py",
            "backend\\scripts\\check_server.cmd",
        ],
    }


def workspace_summary(root: Path) -> dict[str, object]:
    projects = [
        p for p in root.iterdir()
        if p.is_dir() and p.name not in {".git", "node_modules", "__pycache__"}
    ]
    top_scripts = sorted(
        p.name for p in root.iterdir()
        if p.is_file() and p.suffix.lower() in {".cmd", ".ps1", ".vbs"}
    )
    return {
        "root": str(root),
        "mode": "workspace",
        "top_level_scripts": top_scripts,
        "projects": {p.name: project_summary(p) for p in sorted(projects, key=lambda item: item.name)},
        "security_note": "Secrets and database contents are never printed; only presence and safe metadata are reported.",
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Print a safe White workspace/project health snapshot.")
    parser.add_argument("root", nargs="?", default=".", help="Workspace or project root path")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not root.exists():
        print(json.dumps({"root": str(root), "exists": False}, ensure_ascii=False, indent=2))
        return 1

    if root.name.upper() == "MLB" and (root / "backend").exists():
        payload = {"root": str(root), "mode": "mlb-project", **mlb_summary(root)}
    else:
        payload = workspace_summary(root)

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
