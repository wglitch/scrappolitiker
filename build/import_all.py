from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from importers.common import SourceSpec, load_json, save_json, validate_records
from importers.manual_csv import import_manual_csv
from importers.riksdagen import import_riksdagen
from importers.troman import import_troman

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    all_records: list[dict] = []
    all_records.extend(import_riksdagen())

    for row in load_json(ROOT / "sources" / "kommuner.json"):
        if row.get("system") == "troman":
            all_records.extend(import_troman(SourceSpec(**row)))

    all_records.extend(import_manual_csv(ROOT / "data" / "manual_uppdrag.csv"))

    errors = validate_records(all_records)
    if errors:
        raise SystemExit("\n".join(errors))

    save_json(ROOT / "data" / "all-uppdrag.json", all_records)


if __name__ == "__main__":
    main()
