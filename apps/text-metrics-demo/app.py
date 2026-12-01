"""Explore TF-IDF similarity in built-in educational examples."""

from pathlib import Path
import sys

import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab_ui import start_lab

start_lab("Text Metrics", "See how shared terms change the similarity of short passages.")

examples = {
    "Topic overlap": [
        "Researchers measure firm productivity with survey data",
        "Survey data help researchers measure productivity",
        "A recipe explains how to prepare vegetable soup",
    ],
    "Duplicate text": [
        "Bird migration patterns vary across seasons",
        "Bird migration patterns vary across seasons",
        "A coastal observatory measures tides",
    ],
}
scenario = st.radio("Sample texts", list(examples), horizontal=True)
for index, sentence in enumerate(examples[scenario], start=1):
    st.markdown(f"**Text {index}** · {sentence}")

ngram = st.radio("Token size", ["Words", "Adjacent word pairs"], horizontal=True)
vectorizer = TfidfVectorizer(ngram_range=(1, 1) if ngram == "Words" else (2, 2))
vectors = vectorizer.fit_transform(examples[scenario])
scores = cosine_similarity(vectors)
labels = ["Text 1", "Text 2", "Text 3"]

first_pair, second_pair, third_pair = st.columns(3)
first_pair.metric("Text 1 vs. Text 2", f"{scores[0, 1]:.3f}")
second_pair.metric("Text 1 vs. Text 3", f"{scores[0, 2]:.3f}")
third_pair.metric("Text 2 vs. Text 3", f"{scores[1, 2]:.3f}")
st.dataframe(pd.DataFrame(scores, index=labels, columns=labels).round(3), width="stretch")
st.caption("TF-IDF cosine similarity reflects overlap in the selected tokens. A score of 1 indicates identical vectors.")
