from __future__ import annotations
import pandas as pd
from gensim import corpora, models
from .config import VERSES_CSV

def lda_topics(num_topics: int = 10, min_df: int = 5):
    df = pd.read_csv(VERSES_CSV)
    texts = [str(v).split() for v in df["verse_norm"].tolist()]
    dictionary = corpora.Dictionary(texts)
    dictionary.filter_extremes(no_below=min_df, no_above=0.4)
    corpus = [dictionary.doc2bow(t) for t in texts]
    lda = models.LdaModel(corpus=corpus, id2word=dictionary, num_topics=num_topics, passes=5)
    topics = lda.print_topics(num_words=8)
    return lda, dictionary, topics

if __name__ == "__main__":
    lda, dct, topics = lda_topics()
    for i, t in enumerate(topics):
        print(f"Topic {i}: {t}")
