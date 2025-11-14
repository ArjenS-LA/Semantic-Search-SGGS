from __future__ import annotations
import unicodedata
import regex as re
from pdfminer.high_level import extract_text
from .config import RAW_PDF, RAW_TXT, CLEAN_FILE

CONTROL_CHARS = "\u200C\u200D\uFEFF\u2060\u00A0"
RE_CONTROL = re.compile(f"[{CONTROL_CHARS}]")
RE_SPACES = re.compile(r"[ \t]+")
RE_MULTI_NL = re.compile(r"\n{2,}")

def read_source() -> str:
    if RAW_PDF.exists():
        text = extract_text(str(RAW_PDF))
        if not text or not text.strip():
            raise ValueError("PDF has no extractable text. If scanned, OCR it first (e.g., Tesseract).")
        return text
    if RAW_TXT.exists():
        return RAW_TXT.read_text(encoding="utf-8")
    raise FileNotFoundError(f"Provide a source at {RAW_PDF} (preferred) or {RAW_TXT}.")

def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = RE_CONTROL.sub("", text)
    text = RE_SPACES.sub(" ", text)
    text = RE_MULTI_NL.sub("\n\n", text)
    return text.strip()

def main() -> None:
    raw = read_source()
    clean = normalize_text(raw)
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    CLEAN_FILE.write_text(clean, encoding="utf-8")
    print(f"✅ Wrote cleaned text → {CLEAN_FILE}")

if __name__ == "__main__":
    main()
