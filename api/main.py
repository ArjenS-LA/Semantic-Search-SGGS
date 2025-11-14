from __future__ import annotations
from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List
from src.gurbani_nlp.embeddings import search
from src.gurbani_nlp.ner import rule_based_ner

app = FastAPI(title="Gurbani NLP API")

class SearchHit(BaseModel):
    id: int
    verse: str
    score: float
    page: int | None = None
    raag: str | None = None
    section: str | None = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/search", response_model=List[SearchHit] )
def search_endpoint(q: str = Query(..., description="Query in English or Gurmukhi"), k: int = 5):
    df = search(q, k=k)
    return df.to_dict(orient="records")

class NerSpan(BaseModel):
    text: str
    label: str
    start: int
    end: int

@app.get("/ner", response_model=List[NerSpan])
def ner_endpoint(text: str):
    spans = rule_based_ner(text)
    return [{"text": t, "label": l, "start": s, "end": e} for (t, l, (s, e)) in spans]
