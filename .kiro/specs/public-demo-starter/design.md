# Design

The shared `lab_ui.py` module provides a page header and consistent layout. Each app owns its sample data, controls and analysis. The Data Profile scenario injects two missing cells and repeats one complete record. The Text Metrics scenario selector loads a fixed three-passage corpus. Its token-size control refits the vectorizer before computing similarity.
