# Technical Guidance

- Python 3.10+.
- Streamlit for the two small demonstration interfaces.
- Use pandas for tabular summaries and scikit-learn for the introductory TF-IDF example.
- Keep dependencies small and declared in the root `requirements.txt`.
- Do not add network calls, telemetry, secrets, or external data dependencies.
- Never commit local datasets, generated outputs, credentials, or private files.
- Preserve the root-level `.kiro/` directory in version control.
