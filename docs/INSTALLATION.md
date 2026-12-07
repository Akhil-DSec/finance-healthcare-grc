# Installation

## Requirements

- Python 3.12 (tested on 3.12.3)
- pip

## Steps

```bash
git clone https://github.com/Akhil-DSec/finance-healthcare-grc.git
cd finance-healthcare-grc
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/seed_data.py
.venv/bin/streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

## Tests

```bash
.venv/bin/python -m pytest tests/ -q
```

Expected: 53 passed.

## Regenerate diagrams

```bash
.venv/bin/python scripts/make_diagrams.py
```

This re-seeds the database and writes `docs/architecture.png` plus two
charts in `docs/screenshots/`.

## Generate report PDFs

```bash
.venv/bin/python -c "
import sys; sys.path.insert(0, '.')
from src.database import connect
from src.reports import build_report_text, export_pdf
c = connect('data/finance-healthcare-grc.db')
for r in ('hipaa_gap', 'pci_readiness', 'glba_ffiec', 'executive', 'remediation'):
    export_pdf(r, build_report_text(r, c), f'reports/{r}.pdf')
"
```

## Troubleshooting

- **"Database not found"** in the app: run `python scripts/seed_data.py` first.
- **Streamlit port in use**: `streamlit run app.py --server.port 8507`.
- **PDF export fails**: reportlab is in `requirements.txt`; if it cannot be
  installed on your platform, CSV and Markdown reports still work — see
  `docs/LIMITATIONS.md`.
