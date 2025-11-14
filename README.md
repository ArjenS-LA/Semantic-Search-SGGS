<<<<<<< HEAD
# Semantic-Search-SGGS
NLP Pipeline for Semantic Search
=======
# Gurbani NLP Project (Drop-in Starter)
Ingests **Unicode text-based PDFs** (preferred) or UTF-8 `.txt`, normalizes Gurmukhi, segments verses, tokenizes, builds embeddings for semantic search, and offers a minimal API + UI.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Put your source at data/raw/gurbani.pdf (Unicode text-based) or data/raw/gurbani.txt
python -m src.gurbani_nlp.ingest
python -m src.gurbani_nlp.segment
python -m src.gurbani_nlp.embeddings

uvicorn api.main:app --reload
streamlit run ui/app.py
```
>>>>>>> a53b4b4 (Initial Version 1.0 commit)
