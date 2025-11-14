import streamlit as st
from src.gurbani_nlp.embeddings import search
from src.gurbani_nlp.ner import rule_based_ner
from src.gurbani_nlp.transliterate import gurmukhi_to_latin

st.set_page_config(page_title="Gurbani NLP Demo", layout="wide")
st.title("📜 Gurbani NLP Demo")

with st.expander("About this demo", expanded=False):
    st.markdown("Semantic search over verses and a simple rule-based NER. Optional transliteration below.")

query = st.text_input("Search Gurbani (English or Gurmukhi)", "equality service compassion")
transliterate_toggle = st.checkbox("Show Latin transliteration of verses", value=False)

if st.button("Search", type="primary"):
    hits = search(query, k=10)
    for _, row in hits.iterrows():
        st.markdown("---")
        verse = row["verse"]
        st.write(f"**Verse ID:** {row['id']}  •  **Score:** {row['score']:.3f}")
        st.write(verse)
        if transliterate_toggle:
            try:
                st.caption(gurmukhi_to_latin(verse))
            except Exception:
                st.caption("(transliteration unavailable)")
        spans = rule_based_ner(verse)
        if spans:
            st.write("**Entities:**")
            for t, l, (s, e) in spans:
                st.code(f"{t} [{l}] ({s},{e})")
