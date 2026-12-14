# Thenkoodu Kaapi data visualization

**Repository:** [jrba-dataviz-urk23cs7007](https://github.com/Eucharista16/jrba-dataviz-urk23cs7007) (public).

**Live dashboard:** [Open the interactive dashboard](https://eucharista16.github.io/jrba-dataviz-urk23cs7007/) (GitHub Pages, `/docs`).

The repository is public. GitHub Pages is deployed from branch `main`, folder `/docs`. The latest Actions checks passed.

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
