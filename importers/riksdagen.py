from __future__ import annotations

from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen


def import_riksdagen() -> list[dict]:
    """Stub för riksdagsimport (byggs ut i nästa steg)."""
    url = "https://data.riksdagen.se/personlista/?utformat=json"
    req = Request(url, headers={"User-Agent": "scrappolitiker-bot/0.1"})
    try:
        with urlopen(req, timeout=30):
            pass
    except (HTTPError, URLError, TimeoutError):
        return []
    return []
