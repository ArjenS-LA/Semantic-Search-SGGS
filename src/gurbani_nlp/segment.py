from __future__ import annotations
import csv
from dataclasses import dataclass
from .config import CLEAN_FILE, VERSES_CSV

@dataclass
class Verse:
    id: int
    source: str
    page: int | None
    raag: str | None
    section: str | None
    verse: str
    verse_norm: str

def basic_iter(clean_text: str):
    # Split by blank line paragraphs; adjust for your source format if needed
    for chunk in (c.strip() for c in clean_text.split("\n\n")):
        if chunk:
            yield chunk

def main() -> None:
    if not CLEAN_FILE.exists():
        raise FileNotFoundError("Run ingest first to create cleaned text.")
    text = CLEAN_FILE.read_text(encoding="utf-8")

    verses: list[Verse] = []
    for i, chunk in enumerate(basic_iter(text)):
        verses.append(Verse(i, "SGGS", None, None, None, chunk, chunk))

    VERSES_CSV.parent.mkdir(parents=True, exist_ok=True)
    with VERSES_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "source", "page", "raag", "section", "verse", "verse_norm"])
        for v in verses:
            w.writerow([v.id, v.source, v.page or "", v.raag or "", v.section or "", v.verse, v.verse_norm])
    print(f"✅ Wrote {len(verses)} verses → {VERSES_CSV}")

if __name__ == "__main__":
    main()
