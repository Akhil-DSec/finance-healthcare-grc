# Development Log — Finance & Healthcare Compliance GRC Platform

## 2026-12-07 — Build day

- Created project skeleton in `~/workspace/finance-healthcare-grc/` with a
  per-project virtualenv (`.venv`, Python 3.12.3) and installed
  streamlit 1.68.0, pandas 3.1.2, plotly 7.2.0, matplotlib 3.11.2,
  reportlab 5.1.3, pytest 9.2.0.
- Wrote `src/frameworks.py` with version-labelled framework definitions:
  HIPAA Security Rule (18 standards: 9 administrative, 4 physical,
  5 technical), PCI DSS v4.0 (12 requirements, official names), GLBA
  Safeguards Rule (9 elements), FFIEC IT Examination Handbook (8 domains),
  SOC 2 (5 categories), NIST CSF 2.0 (6 functions).
- Wrote `src/models.py`, `src/database.py` (6 SQLite tables), `src/risk.py`
  (1–5 likelihood × impact, inherent vs residual), `src/audit.py`
  (finding creation/closure, remediation rate), `src/vendor.py` (BAA
  tracking, third-party tiers), `src/policy.py`, `src/reports.py`
  (CSV + Markdown + PDF via reportlab, 5 reports).
- Wrote `scripts/seed_data.py` for the fictional "Meridian Health & Capital"
  scenario: 70 controls (HIPAA 30, PCI 12, GLBA 9, FFIEC 8, SOC 2 5,
  NIST 6), 20 risks, 3 audits, 14 findings, 7 vendors, 10 policies.
- Fixed a column-mapping bug in seed inserts (effectiveness column) and a
  tuple-unpacking bug in `framework_progress`.
- Wrote `app.py` (Streamlit, 7 pages) and `scripts/make_diagrams.py`
  (architecture diagram + 2 charts from real seeded data).
- Wrote 53 pytest tests in 3 files; first run: 3 failures (2 test bugs,
  1 real bug — unknown report raised KeyError instead of ValueError).
  Fixed all three; re-run: **53 passed in 0.39s**.
- Generated all 5 reports as PDFs (reportlab worked, so PDF is supported).
- Streamlit smoke test: **HTTP 200** on port 8507, then killed.
- Wrote docs: README, ARCHITECTURE, INSTALLATION, TECHNICAL, TEST_CASES,
  TEST_RESULTS, LIMITATIONS, FUTURE, OWNERSHIP, INTERVIEW_PREP, RESUME,
  LINKEDIN.
- Local git repo initialised; author Akhil Reddy Bade <badeakhil.k@gmail.com>.
  Not pushed to GitHub (parent handles that).
