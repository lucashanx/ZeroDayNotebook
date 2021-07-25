"""Manage the little prompt templates that keep ZeroDayNotebook feeling personal."""

import json
from pathlib import Path
from random import choice
from typing import Dict, Iterable, List, Optional

_TEMPLATES_FILE = Path(__file__).resolve().parent.parent / "data" / "templates.json"


def _load() -> List[Dict[str, str]]:
    if not _TEMPLATES_FILE.exists():
        return []
    with _TEMPLATES_FILE.open() as handle:
        return json.load(handle)


def pick_template(lens: Optional[str] = None) -> Dict[str, str]:
    templates = _load()
    filtered: List[Dict[str, str]] = [t for t in templates if (lens is None or t.get("lens") == lens)]
    if not filtered:
        filtered = templates
    return choice(filtered) if filtered else {}


def all_templates() -> Iterable[Dict[str, str]]:
    return _load()
