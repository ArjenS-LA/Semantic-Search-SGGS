from __future__ import annotations
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
from .config import VERSES_CSV, VERSES_PARQUET, EMB_MODEL_NAME, EMB_CACHE_NPY

def build_embeddings(model_name: str = EMB_MODEL_NAME) -> None:
    df = pd.read_csv(VERSES_CSV)
    model = SentenceTransformer(model_name)
    emb = model.encode(df["verse_norm"].tolist(), normalize_embeddings=True, show_progress_bar=True)
    np.save(EMB_CACHE_NPY, emb)
    df.to_parquet(VERSES_PARQUET, index=False)
    print(f"✅ Saved embeddings → {EMB_CACHE_NPY}\n✅ Saved verses → {VERSES_PARQUET}")

def search(query: str, k: int = 5, model_name: str = EMB_MODEL_NAME) -> pd.DataFrame:
    df = pd.read_parquet(VERSES_PARQUET)
    if not Path(EMB_CACHE_NPY).exists():
        build_embeddings(model_name)
    emb = np.load(EMB_CACHE_NPY)
    q_model = SentenceTransformer(model_name)
    q_vec = q_model.encode([query], normalize_embeddings=True)
    sims = cosine_similarity(q_vec, emb)[0]
    idx = np.argsort(-sims)[:k]
    out = df.iloc[idx].copy()
    out["score"] = sims[idx]
    return out[["id", "verse", "score", "page", "raag", "section"]]

if __name__ == "__main__":
    build_embeddings()
    print(search("equality and service", 3))
