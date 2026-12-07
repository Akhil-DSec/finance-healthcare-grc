# Test Results

Run on 2026-12-07, Python 3.12.3, in the project virtualenv.

## pytest

```
$ .venv/bin/python -m pytest tests/ -q
.....................................................                    [100%]
53 passed in 0.39s
```

First run: 50 passed, 3 failed. The failures were fixed and the suite
re-run green:
- `test_pci_seed_has_12_controls` — test bug (lexicographic sort of "Req 10"
  vs "Req 2"); fixed the test to compare sorted sets.
- `test_unknown_report_rejected` — real bug: `build_report_text` raised
  KeyError instead of ValueError for an unknown report; fixed in
  `src/reports.py` to validate the report id first.
- `test_audit_finding_creation` — test bug (expected Open count 3 after
  adding a finding to 3 existing; correct expectation is 4); fixed the test.

## Streamlit smoke test

```
$ streamlit run app.py --server.port 8507 --server.headless true
$ curl -s -o /dev/null -w "HTTP %{http_code}" http://localhost:8507/
HTTP 200
```

Server killed after the check. No dashboard screenshot was taken — the VM
is headless; the user must take one on their own machine (see LIMITATIONS.md).

## Real dashboard figures (from the seeded database)

Queried live from `data/finance-healthcare-grc.db` after seeding:

| Measure | Value |
|---|---|
| Controls (total) | 70 |
| HIPAA controls | 30 (19 implemented, 63.3%) |
| PCI DSS controls | 12 (8 implemented, 66.7%) |
| GLBA controls | 9 (5 implemented, 55.6%) |
| FFIEC controls | 8 (5 implemented, 62.5%) |
| SOC 2 controls | 5 (3 implemented, 60.0%) |
| NIST CSF controls | 6 (3 implemented, 50.0%) |
| HIPAA open gaps | 11 |
| Risks | 20 |
| Risk severity mix (inherent) | Critical 4, High 12, Medium 4, Low 0 |
| Mean inherent risk score | 14.05 |
| Audits | 3 |
| Findings | 14 (11 open, 3 closed) |
| Remediation rate | 21.4% |
| Vendors | 7 |
| Vendors handling PHI without a signed BAA | 1 (Summit Medical Billing, V-04) |
| BAAs expiring within 90 days of 2026-12-07 | 1 (ClearPath Collections, V-06, expires 2026-12-31) |
| Policies | 10 (9 approved, avg acknowledgement 90.2%) |

## Report generation

All 5 reports generated as PDFs via reportlab and verified as valid PDF
files (header `%PDF`, each > 1 KB):

- `reports/hipaa_gap.pdf` (2,965 bytes)
- `reports/pci_readiness.pdf` (2,638 bytes)
- `reports/glba_ffiec.pdf` (1,966 bytes)
- `reports/executive.pdf` (2,362 bytes)
- `reports/remediation.pdf` (2,917 bytes)

## Diagrams

- `docs/architecture.png` (137,489 bytes) — architecture diagram
- `docs/screenshots/framework-implementation.png` (43,615 bytes) — chart from real seeded data
- `docs/screenshots/risk-heatmap.png` (25,646 bytes) — chart from real seeded data
