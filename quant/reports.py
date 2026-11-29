"""Research notes published on the site (DCF, credit, Python analysis).

One Markdown file per note in reports/, named YYYY-MM-DD-short-name.md, starting with:

    ---
    title: LVMH: DCF valuation
    date: 2026-11-29
    type: DCF                 # DCF, Credit or Python
    ticker: MC.PA             # optional: shows the live price on the page
    target: 720               # optional: target price, shows the upside
    rating: Buy               # optional
    summary: One or two sentences shown in the list and on the home page.
    ---

Files starting with "_" (like _template.md) are ignored. Push the file to GitHub and the
site shows it a minute later.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
TYPES = ["DCF", "Credit", "Python"]


def _parse(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    head, _, body = text[3:].partition("\n---")
    meta = {}
    for line in head.strip().splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip().lower()] = value.split("  #")[0].strip()
    if not meta.get("title"):
        return None
    try:
        meta["date"] = date.fromisoformat(meta.get("date") or path.name[:10])
    except ValueError:
        meta["date"] = None
    if meta.get("target"):
        try:
            meta["target"] = float(meta["target"].replace(",", "."))
        except ValueError:
            meta["target"] = None
    meta["slug"] = path.stem
    meta["body"] = body.lstrip("\n")
    return meta


def load() -> list[dict]:
    """All notes, newest first."""
    notes = [n for p in REPORTS_DIR.glob("*.md") if not p.name.startswith("_") and (n := _parse(p))]
    return sorted(notes, key=lambda n: (n["date"] or date.min, n["slug"]), reverse=True)
