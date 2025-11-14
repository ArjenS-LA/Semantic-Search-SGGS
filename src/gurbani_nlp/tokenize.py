from __future__ import annotations
import pandas as pd
from indic_nlp_library.indic_nlp_resources import common
from indicnlp.tokenize import indic_tokenize
from .config import VERSES_CSV

LANG = "pa"  # Punjabi (Gurmukhi)

def tokenize_line(s: str) -> list[str]:
    return list(indic_tokenize.trivial_tokenize(s, lang=LANG))

def demo_tokenize(n: int = 5) -> None:
    df = pd.read_csv(VERSES_CSV)
    for _, row in df.head(n).iterrows():
        print("🕉️ Verse:", row["verse"])
        print("🔹 Tokens:", tokenize_line(row["verse_norm"]))
        print()

if __name__ == "__main__":
    demo_tokenize()
