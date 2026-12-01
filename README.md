# AI-Powered Data Science Research Lab

A reusable Streamlit page shell with two independent sample apps. **Data Profile** finds missing cells and repeated records. **Text Metrics** compares short passages with TF-IDF cosine similarity. Both run with synthetic examples and local computation.

## Run the two apps

Requires Python 3.10 or newer. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run apps/data-profile-demo/app.py --server.port 8501
```

In a second terminal at the repository root:

```bash
python -m streamlit run apps/text-metrics-demo/app.py --server.port 8502
```

Open http://localhost:8501 and http://localhost:8502.

- **Data Profile:** Select **Quality stress test**. Expect 7 rows, 2 missing cells, and 2 rows in a duplicate group. Enable **Show flagged rows only** to see 4 records.
- **Text Metrics:** Select **Duplicate text**. Expect 1.000 for the identical pair and 0.000 for the other two pairs. Switch to **Topic overlap** and change the token size to compare feature definitions. Open **Why this score?** to see the shared terms and their contributions for any pair.

## Extend the template

Copy either app folder, call `start_lab(title, lead)` from `lab_ui.py`, and replace the scenario controls and analysis. The root Streamlit config provides the theme. Each folder keeps its own entry point and sample inputs. The root [Kiro spec](.kiro/specs/public-demo-starter/) documents the use cases and acceptance criteria.

## Data and license

All examples are built in. The apps accept no external files or text and do not send sample data to a remote service. See [privacy notes](docs/PRIVACY.md) and the [MIT license](LICENSE).
