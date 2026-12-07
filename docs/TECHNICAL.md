# Technical Notes

## Risk scoring

- Likelihood and impact are integers 1–5 (enforced by SQLite CHECK
  constraints and by `validate_rating` in `src/risk.py`).
- Inherent score = likelihood × impact, range 1–25.
- Residual score = round(inherent × (1 − control_effectiveness)), floored
  at 1 so a risk never scores 0 while it is still open.
- Severity bands: Critical ≥ 20, High 12–19, Medium 5–11, Low 1–4.

## BAA logic

- A Business Associate Agreement is required if and only if the vendor's
  `data_handled` is PHI (45 CFR 164.502(e), 164.504(e)).
- `vendors_missing_baa()` returns PHI vendors without a signed BAA.
- `baas_expiring_soon()` flags signed BAAs expiring within 90 days
  (configurable) of a given date.
- `add_vendor()` refuses a PHI vendor with BAA status "Not Required".

## Audit / remediation

- Findings have status Open / In Progress / Closed / Overdue.
- `overdue_findings(conn, today)` returns open findings past their due date.
- Remediation rate = closed findings ÷ total findings (21.4% in seed data:
  3 of 14 closed).

## Reports

- `build_report_text()` returns Markdown; every report carries the
  synthetic-lab disclaimer.
- `rows_to_csv()` exports any control/risk row list as CSV.
- `export_pdf()` uses reportlab Platypus (SimpleDocTemplate, A4). PDF was
  verified working in this environment (5 PDFs generated).

## Database

- SQLite, 6 tables, foreign key from findings.audit_id → audits.id.
- `PRAGMA foreign_keys = ON` is set on every connection.
- The DB file is git-ignored; `scripts/seed_data.py` regenerates it
  deterministically (same counts every run).

## Framework versions

- HIPAA Security Rule, 45 CFR Part 164 Subpart C
- PCI DSS v4.0 (March 2022)
- GLBA Safeguards Rule, 16 CFR Part 314 (2021 amendments)
- FFIEC IT Examination Handbook (booklet domains)
- SOC 2 Trust Services Criteria (2017, rev. 2022)
- NIST CSF 2.0 (February 2024)

## Known code decisions

- `framework_progress()` returns `(implemented, total, pct)` per framework;
  "Implemented" counts both "Implemented" and "Implemented - Effective".
- The app reads the database on every page load (no caching), so edits made
  via `seed_data.py` are reflected immediately.
