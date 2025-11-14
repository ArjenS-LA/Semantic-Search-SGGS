from __future__ import annotations
import re

GURUS = ["ਨਾਨਕ", "ਗੁਰੂ ਨਾਨਕ", "ਅੰਗਦ", "ਅਮਰ ਦਾਸ", "ਰਾਮ ਦਾਸ", "ਅਰਜਨ", "ਹਰਿਗੋਬਿੰਦ", "ਹਰੀ ਰਾਇ", "ਹਰਕ੍ਰਿਸ਼ਨ", "ਤੇਗ਼ ਬਹਾਦਰ", "ਗੋਬਿੰਦ ਸਿੰਘ"]
CONCEPTS = ["ਸੇਵਾ", "ਨਾਮ", "ਕਿਰਪਾ", "ਨਿਰਮਲ", "ਧਰਮ", "ਸਚ", "ਪ੍ਰੇਮ", "ਸੰਤੋਖ"]
PLACES = ["ਅੰਮ੍ਰਿਤਸਰ", "ਕਰਤਾਰਪੁਰ", "ਨਨਕਾਣਾ", "ਹਰਿਮੰਦਰ", "ਸਰੋਵਰ"]

PAT_GURUS = re.compile("|".join(map(re.escape, sorted(GURUS, key=len, reverse=True))))
PAT_CONCEPTS = re.compile("|".join(map(re.escape, sorted(CONCEPTS, key=len, reverse=True))))
PAT_PLACES = re.compile("|".join(map(re.escape, sorted(PLACES, key=len, reverse=True))))

def rule_based_ner(text: str):
    out = []
    for label, pat in [("PERSON", PAT_GURUS), ("CONCEPT", PAT_CONCEPTS), ("PLACE", PAT_PLACES)]:
        for m in pat.finditer(text):
            out.append((m.group(0), label, (m.start(), m.end())))
    return sorted(out, key=lambda x: x[2][0])
