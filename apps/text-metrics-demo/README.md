# Text Metrics

From the repository root, run `python -m streamlit run apps/text-metrics-demo/app.py --server.port 8502`. Select a built-in sample and compare word and adjacent-word-pair TF-IDF vectors using cosine similarity.

Open **Why this score?** and select a text pair. The shared terms are sorted by contribution to the score. Pairs with no shared terms have zero similarity.
