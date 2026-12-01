# Requirements

1. Provide a shared page shell and two independently runnable Streamlit apps.
2. Data Profile must report missing cells and all rows belonging to a full-row duplicate group. The flagged filter must include both types of record.
3. Text Metrics must compute a symmetric pairwise TF-IDF cosine similarity matrix. The duplicate example must score 1 for the identical pair.
4. The apps must use built-in sample inputs and local computation. The repository must include a visible MIT license and root-level Kiro guidance.
5. Text Metrics must explain a selected pair by listing shared terms in descending contribution order. Contributions must sum to the cosine similarity; a pair with zero shared terms must have an explicit empty state.
