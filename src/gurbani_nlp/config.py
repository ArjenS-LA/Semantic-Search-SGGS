from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW = DATA / "raw"
CLEAN = DATA / "clean"
ARTIFACTS = DATA / "artifacts"

# Prefer Unicode text-based PDF; fallback to UTF-8 TXT
RAW_PDF = RAW / "gurbani.pdf"
RAW_TXT = RAW / "gurbani.txt"
CLEAN_FILE = CLEAN / "gurbani_clean.txt"
VERSES_CSV = CLEAN / "verses.csv"

EMB_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
EMB_CACHE_NPY = ARTIFACTS / "embeddings.npy"
VERSES_PARQUET = ARTIFACTS / "verses.parquet"

CLEAN.mkdir(parents=True, exist_ok=True)
ARTIFACTS.mkdir(parents=True, exist_ok=True)
