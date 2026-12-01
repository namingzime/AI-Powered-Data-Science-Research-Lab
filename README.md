# AI-Powered Data Science Research Lab

A small, public starter repository with two independent educational demo apps and a root-level Kiro configuration.

## Repository layout

```text
.
├── .kiro/                 # Kiro project guidance and demo spec
├── apps/
│   ├── data-profile-demo/ # App 1: inspect a small tabular dataset
│   └── text-metrics-demo/ # App 2: explore basic text similarity
├── docs/
├── LICENSE
├── requirements.txt
└── README.md
```

## Quick start

Use Python 3.10 or later.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Run either app independently from the repository root:

```bash
streamlit run apps/data-profile-demo/app.py
streamlit run apps/text-metrics-demo/app.py
```

## Privacy and data policy

- The examples use generated, synthetic sample data only.
- Do not commit private, confidential, personal, proprietary, or unpublished research data.
- Do not add private paper code, manuscripts, drafts, results, credentials, API keys, or local datasets.
- Local data and common generated files are excluded by `.gitignore`.
- The `.kiro/` directory is intentionally tracked at the repository root.

## License

MIT. See [LICENSE](LICENSE).
