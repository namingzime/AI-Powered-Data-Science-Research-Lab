"""Standalone demo: TF-IDF similarity on built-in example sentences."""

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Text Metrics Demo", page_icon="📝")
st.title("Text Metrics Demo")
st.caption("App 2 of 2 · Small educational example; no uploaded text is stored")

examples = [
    "A team studies patterns in public economic data.",
    "Researchers analyze trends in open financial datasets.",
    "A recipe explains how to prepare vegetable soup.",
]

texts = []
for index, sentence in enumerate(examples, start=1):
    texts.append(
        st.text_input(f"Sentence {index}", value=sentence, key=f"sentence_{index}")
    )

if st.button("Calculate cosine similarity", type="primary"):
    if not any(text.strip() for text in texts):
        st.warning("Enter at least one non-empty sentence.")
    else:
        matrix = TfidfVectorizer().fit_transform(texts)
        scores = cosine_similarity(matrix)
        st.subheader("Pairwise cosine similarity")
        st.dataframe(
            {
                f"Sentence {i}": [round(float(value), 3) for value in row]
                for i, row in enumerate(scores, start=1)
            },
            use_container_width=True,
        )
        st.caption("Scores are illustrative and depend on this tiny example corpus.")
