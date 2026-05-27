# Scrappolitiker import-pipeline (första leverans)

Detta repo innehåller första steget för att bygga en importer-/scraperpipeline för politiska förtroendeuppdrag.

## Struktur

- `importers/riksdagen.py` – stub för riksdagsimport via öppna data.
- `importers/troman.py` – importer för Troman-källor (första version med säker fallback).
- `importers/manual_csv.py` – kompletteringsimport från CSV.
- `build/import_all.py` – kör alla importers och skriver `data/all-uppdrag.json`.
- `build/build_frontend_uppdrag.py` – bygger frontendfiler (`uppdrag-index` + bucket-filer).
- `sources/kommuner.json` / `sources/regioner.json` – källkonfiguration.

## Körning

```bash
python build/import_all.py
python build/build_frontend_uppdrag.py
```

## Validering

`build/import_all.py` validerar att varje post har:

- `namn`
- `organ`
- `roll`
- `nivå`
- `källa_url`
- `hämtad_datum`

Om någon post saknar obligatoriskt fält avbryts körningen med fel.

## Kommentar om första leveransen

- Importerarkitekturen är modulär och separerad från frontendfiler.
- `all-uppdrag.json` produceras via importscriptet.
- Troman-importern är defensiv: den gissar inte namn/roller. Vid osäker eller otillgänglig källa returneras inga poster hellre än felaktiga poster.
- För komplettering kan säkra poster läggas i `data/manual_uppdrag.csv` och importeras via `manual_csv`.
