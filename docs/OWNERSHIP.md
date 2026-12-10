# Ownership

This project was built by Akhil Reddy Bade as a portfolio lab project.

- **Author:** Akhil Reddy Bade (GitHub: Akhil-DSec)
- **Built:** 2026-12-07
- **Purpose:** Demonstrate sector-specific GRC work for financial services
  and healthcare — framework mapping, risk scoring, BAA tracking, audit
  remediation, and reporting — using only synthetic data.

## What is original work

- All Python code (`src/`, `app.py`, `scripts/`, `tests/`) was written for
  this project.
- The "Meridian Health & Capital" scenario, all vendor/company names, all
  risks, findings, and figures are invented for this lab.
- Framework mappings are my own summaries of the public standards, with
  versions labelled. I paraphrased, not copied, the standard text.

## What is not mine

- The standards themselves (HIPAA, PCI DSS, GLBA, FFIEC, SOC 2, NIST CSF)
  belong to their respective owners (HHS, PCI SSC, FTC/FFIEC, AICPA, NIST).
- Python libraries used under their own licences (Streamlit, pandas,
  Plotly, matplotlib, reportlab, pytest).

## Honesty statement

- No certification, audit result, or compliance status is claimed anywhere
  in this project. The PCI DSS work is labelled a readiness review, not a
  QSA assessment.
- No real PHI, cardholder data, or PII is used. No real organisation is
  named.
- Every measurable claim in the docs comes from actual test runs or queries
  against the seeded database (see `docs/TEST_RESULTS.md`).
