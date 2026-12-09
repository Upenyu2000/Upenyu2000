"""Shared paths for the run scripts.

PROJECTS_DIR: folder holding clones of the project repositories (default: the folder that
contains this profile repository). Results are written to scripts/portfolio/data/.
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECTS = Path(os.environ.get("PROJECTS_DIR", ROOT.parent))
DATA = ROOT / "scripts" / "portfolio" / "data"


def project(name: str) -> Path:
    """Find a cloned repository by name, ignoring case."""
    for p in PROJECTS.iterdir():
        if p.is_dir() and p.name.lower() == name.lower():
            return p
    raise SystemExit(f"Clone {name} into {PROJECTS} first (or set PROJECTS_DIR).")


def save(name: str, obj, **kw) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / name).write_text(json.dumps(obj, indent=1, **kw))
