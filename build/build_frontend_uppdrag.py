from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from importers.common import load_json, save_json

DATA = ROOT / "data"


def bucket_for_name(name: str) -> str:
    first = (name.strip()[:1] or "").lower()
    return first if "a" <= first <= "z" else "other"


def main() -> None:
    records = load_json(DATA / "all-uppdrag.json")

    per_person: dict[str, dict] = {}
    for rec in records:
        slug = rec["slug"]
        person = per_person.setdefault(slug, {"namn": rec["namn"], "uppdrag": []})
        person["uppdrag"].append(
            {
                k: rec.get(k, "")
                for k in [
                    "nivå",
                    "område",
                    "organ",
                    "roll",
                    "parti",
                    "partiförkortning",
                    "mandatperiod",
                    "källa_url",
                    "hämtad_datum",
                    "import_source",
                    "confidence",
                ]
            }
        )

    buckets = defaultdict(dict)
    index = []
    for slug, payload in sorted(per_person.items(), key=lambda x: x[1]["namn"]):
        bucket = bucket_for_name(payload["namn"])
        buckets[bucket][slug] = payload
        uppdrag = payload["uppdrag"]
        index.append(
            {
                "namn": payload["namn"],
                "slug": slug,
                "bucket": bucket,
                "hasUppdrag": len(uppdrag) > 0,
                "partier": sorted({u.get("partiförkortning", "") for u in uppdrag if u.get("partiförkortning")}),
                "nivåer": sorted({u.get("nivå", "") for u in uppdrag if u.get("nivå")}),
                "områden": sorted({u.get("område", "") for u in uppdrag if u.get("område")}),
            }
        )

    save_json(DATA / "uppdrag-index.json", index)
    for letter in [chr(c) for c in range(ord("a"), ord("z") + 1)] + ["other"]:
        save_json(DATA / f"uppdrag-{letter}.json", buckets.get(letter, {}))


if __name__ == "__main__":
    main()
