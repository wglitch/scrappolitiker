from __future__ import annotations

import csv
from pathlib import Path

from importers.common import slugify_name


def import_manual_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    records: list[dict] = []
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row = dict(row)
            row.setdefault("slug", slugify_name(row.get("namn", "")))
            records.append(row)
    return records
