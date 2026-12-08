# Finance & Healthcare Compliance GRC Platform

A sector-specific Governance, Risk, and Compliance (GRC) platform for
financial services and healthcare, built as a synthetic lab.

**Scenario:** "Meridian Health & Capital" — a fictional combined health
system (community hospital + clinics) and community bank. Every company,
person, and figure in this project is invented.

> **No certification, audit result, or compliance status is claimed.**
> All data is synthetic. No real patient data, cardholder data, PHI, or PII
> is used anywhere. The PCI DSS content is a *readiness* review, not an
> assessment by a Qualified Security Assessor (QSA).

## What it does

- **Dashboard** — framework implementation %, risk severity mix, top risks
- **Frameworks** — HIPAA Security Rule (18 standards, 30 controls),
  PCI DSS v4.0 (12 requirements), GLBA Safeguards Rule, FFIEC IT Examination
  Handbook domains, SOC 2 Trust Services Criteria, NIST CSF 2.0
- **Risk Register** — 20 sector risks (ransomware on EHR, PHI breach, card
  skimming, wire fraud, BAA/vendor failure, cloud misconfig with PHI, insider
  snooping, ATM segmentation failure…), 1–5 likelihood × impact, inherent vs
  residual scoring
- **Audits & Findings** — 3 audits, 14 findings, remediation tracking
- **Vendors & BAAs** — 7 vendors with HIPAA Business Associate Agreement
  tracking and finance third-party risk tiers
- **Policies** — 10 policies incl. HIPAA breach notification workflow
- **Reports** — HIPAA gap, PCI DSS readiness, GLBA/FFIEC summary, executive
  summary, remediation status — as Markdown, CSV, and PDF (reportlab)

## Stack

Python 3.12, Streamlit, SQLite, pandas, Plotly, pytest, reportlab, matplotlib.

## Quick start

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/seed_data.py
.venv/bin/streamlit run app.py
```

Run the tests:

```bash
.venv/bin/python -m pytest tests/ -q
```

## Verification (2026-12-07)

- **53 pytest tests pass in 0.39s** — see `docs/TEST_RESULTS.md`
- **Streamlit smoke test: HTTP 200**
- Seeded data: 70 controls, 20 risks, 3 audits, 14 findings (11 open),
  7 vendors, 10 policies — see `docs/TEST_RESULTS.md` for real figures

## Project layout

```
app.py                  Streamlit app (dashboard, frameworks, risks, audits, vendors, policies, reports)
src/
  frameworks.py         HIPAA / PCI DSS v4.0 / GLBA / FFIEC / SOC 2 / NIST CSF 2.0 definitions
  models.py             Dataclasses: Control, Risk, Audit, Finding, Vendor, Policy
  database.py           SQLite schema and helpers
  risk.py               1-5 likelihood x impact scoring, inherent vs residual
  audit.py              Audit and finding management, remediation tracking
  vendor.py             Third-party risk + HIPAA BAA tracking
  policy.py             Policy lifecycle
  reports.py            CSV / Markdown / PDF report generation
scripts/
  seed_data.py          Seeds the fictional Meridian Health & Capital dataset
  make_diagrams.py      Architecture diagram + charts from real seeded data
tests/                  53 pytest tests
docs/                   Architecture, installation, technical notes, test evidence
```

## Limitations

See `docs/LIMITATIONS.md`. In short: no login (auth lives in the companion
SecureGRC project), no real Splunk or live data, no fabricated screenshots —
the user must take a Streamlit dashboard screenshot on their own machine.

## License

MIT — see `LICENSE`.

## Contact

Questions or opportunities: akhil.cyg@gmail.com
