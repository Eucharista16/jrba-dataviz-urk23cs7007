# Thenkoodu Kaapi data visualization

**Repository:** `https://github.com/Eucharista16/jrba-dataviz-urk23cs7007` (target URL; repository creation and push are pending).

**Live dashboard:** `https://eucharista16.github.io/jrba-dataviz-urk23cs7007/` (target URL; Pages deployment and live checks are pending).

Create the public repository with the exact name `jrba-dataviz-urk23cs7007`. Enable GitHub Pages from branch `main`, folder `/docs`.

Install dependencies with `pip install -r requirements.txt`. Run from the repository root.

| Command | Output |
|---|---|
| `python charts.py` | Five Task 1 charts in `out/` |
| `python bad_charts.py` | Original agency charts |
| `python redesign.py` | Three corrected charts |
| `python dashboard.py` | Interactive page at `docs/index.html` |
| `python story.py` | Annotated story chart |
| `python -m pytest -v` | Automated checks |

The source data files are reproduced unchanged from the assessment PDF attachments. Do not commit `.venv/` or `out/`; both are ignored by Git.
