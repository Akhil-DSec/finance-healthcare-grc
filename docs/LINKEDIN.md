# LinkedIn — Finance & Healthcare Compliance GRC Platform

## Headline for the post

Built a sector-specific GRC platform for finance & healthcare — HIPAA,
PCI DSS v4.0, GLBA/FFIEC, SOC 2, NIST CSF 2.0 — with BAA tracking, a
20-risk register, and audit remediation. All synthetic data, no compliance
claims. 53 tests passing.

## About this project

A hands-on GRC lab for two of the most regulated sectors: financial
services and healthcare. The scenario is a fictional combined health
system and community bank ("Meridian Health & Capital"), so every company,
person, and figure is invented — no real PHI, cardholder data, or PII.

What it covers:

- **HIPAA Security Rule** — 30 controls mapped to the 18 real standards
  (administrative, physical, technical), with gaps documented
- **PCI DSS v4.0** — all 12 requirements, CDE-scoped; labelled a readiness
  review, not a QSA assessment
- **GLBA Safeguards Rule & FFIEC** — safeguards and examination domains
- **SOC 2 & NIST CSF 2.0** — Trust Services Criteria and the six CSF
  functions as the cross-cutting spine
- **Risk register** — 20 sector risks (EHR ransomware, PHI breach, card
  skimming, wire fraud, BAA failure), 1–5 likelihood × impact scoring
- **Vendor & BAA tracking** — BAA required iff a vendor handles PHI;
  flags the one vendor with PHI and no signed BAA
- **Audits & remediation** — 3 audits, 14 findings, 21.4% remediation rate
- **Reports** — HIPAA gap, PCI readiness, GLBA/FFIEC, executive, and
  remediation reports in CSV, Markdown, and PDF

Built with Python, Streamlit, SQLite, pandas, Plotly, and pytest.
Verified: 53 tests passing, Streamlit smoke test HTTP 200.

Repo: https://github.com/Akhil-DSec/finance-healthcare-grc
