"""Shared helpers for the spikes. Boilerplate only."""

import json
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "fixtures" / "raw"

load_dotenv(ROOT / ".env")


def save_fixture(name: str, data) -> Path:
    """Write a raw response to fixtures/raw/<name>_<timestamp>.json (or .html for strings)."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    if isinstance(data, str):
        path = RAW_DIR / f"{name}_{stamp}.html"
        path.write_text(data)
    else:
        path = RAW_DIR / f"{name}_{stamp}.json"
        path.write_text(json.dumps(data, indent=2, default=str))
    print(f"saved {path.relative_to(ROOT)}")
    return path
