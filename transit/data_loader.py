"""
Data Loader — Load and query JSON route/stand data.
"""

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def load_routes() -> list:
    """Load all routes from routes.json."""
    with open(DATA_DIR / "routes.json") as f:
        data = json.load(f)
    return data["routes"]


def load_stands() -> list:
    """Load all stands from stands.json."""
    with open(DATA_DIR / "stands.json") as f:
        data = json.load(f)
    return data["stands"]


def load_tips() -> dict:
    """Load travel tips."""
    tips_path = DATA_DIR / "tips.json"
    if tips_path.exists():
        with open(tips_path) as f:
            return json.load(f)
    return {"tips": []}
