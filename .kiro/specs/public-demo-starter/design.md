# Design

The shared `lab_ui.py` module provides a page header and consistent layout. Each app owns its sample data, controls and analysis. The Data Profile scenario injects two missing cells and repeats one complete record. The Text Metrics scenario selector loads a fixed three-passage corpus. Its token-size control refits the vectorizer before computing similarity.

The Text Metrics explainer follows a design reviewed in Kiro IDE. Each common term contributes the product of its TF-IDF weights in the two L2-normalized vectors. The sparse elementwise product gives the shared terms directly. Sort by decreasing contribution and then by term for ties. The same method applies to words and adjacent word pairs.
