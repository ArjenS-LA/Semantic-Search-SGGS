from __future__ import annotations
from aksharamukha import transliterate

SCHEME_SRC = "Gurmukhi"
SCHEME_DST = "IAST"  # or HK/ISO/ITRANS

def gurmukhi_to_latin(s: str, dst: str = SCHEME_DST) -> str:
    return transliterate.process(SCHEME_SRC, dst, s)

def latin_to_gurmukhi(s: str, src: str = "IAST") -> str:
    return transliterate.process(src, SCHEME_SRC, s)

if __name__ == "__main__":
    print(gurmukhi_to_latin("ਸਤਿਨਾਮੁ ਕਰਤਾ ਪੁਰਖੁ"))
