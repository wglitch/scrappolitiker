from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Iterable


def today_iso() -> str:
    return date.today().isoformat()


def slugify_name(name: str) -> str:
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")


REQUIRED_FIELDS = ["namn", "organ", "roll", "nivå", "källa_url", "hämtad_datum"]


def validate_records(records: Iterable[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for i, rec in enumerate(records):
        for field in REQUIRED_FIELDS:
            if not str(rec.get(field, "")).strip():
                errors.append(f"Post {i} saknar obligatoriskt fält: {field}")
    return errors


@dataclass
class SourceSpec:
    namn: str
    nivå: str
    system: str
    base_url: str
