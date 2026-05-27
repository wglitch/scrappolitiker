from __future__ import annotations

from html.parser import HTMLParser
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from importers.common import SourceSpec, slugify_name, today_iso


class _SimpleLinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href")
        if href:
            self.links.append(href)


def fetch_html(url: str) -> str:
    req = Request(url, headers={"User-Agent": "scrappolitiker-bot/0.1"})
    with urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def import_troman(source: SourceSpec) -> list[dict]:
    """
    Första version: hämtar startsidan och identifierar potentiella länkar.
    Full tabellparsing kan byggas på när strukturen verifierats.
    """
    try:
        html = fetch_html(source.base_url)
    except (HTTPError, URLError, TimeoutError):
        return []

    parser = _SimpleLinkCollector()
    parser.feed(html)
    fetched = today_iso()

    # Första leverans: skapa spårbara 'upptäckta organ'-poster när länkar antyder organ.
    records: list[dict] = []
    seen = set()
    for href in parser.links:
        lower = href.lower()
        if not any(key in lower for key in ["namnd", "styrelse", "fullmaktige", "utskott", "beredning", "bolag"]):
            continue
        organ = href.strip("/").split("/")[-1].replace("-", " ").title()
        key = organ.lower()
        if key in seen:
            continue
        seen.add(key)
        records.append(
            {
                "namn": "",
                "slug": "",
                "nivå": source.nivå,
                "område": source.namn,
                "organ": organ,
                "roll": "",
                "parti": "",
                "partiförkortning": "",
                "mandatperiod": "",
                "startdatum": "",
                "slutdatum": "",
                "källa_namn": f"{source.namn} / Troman Publik",
                "källa_url": urljoin(source.base_url, href),
                "hämtad_datum": fetched,
                "import_source": "troman",
                "confidence": "low",
            }
        )
    return [r for r in records if r["namn"] and r["roll"]]
