# Future Work

Ideas for extending this lab, in rough priority order:

1. **Authentication** — port the SecureGRC login/RBAC into this app
   (admin, GRC analyst, auditor, read-only) instead of running open.
2. **Dashboard screenshot** — take a real screenshot on a machine with a
   display and add it to `docs/screenshots/`.
3. **Charts in PDF reports** — embed the matplotlib charts into the
   reportlab PDFs.
4. **More frameworks** — add NYDFS 23 NYCRR 500 (financial services) and
   HITRUST CSF mappings, clearly labelled as lab mappings.
5. **Breach notification simulator** — walk through the 45 CFR 164.400–414
   notification decision tree with a synthetic breach scenario.
6. **Vendor questionnaire scoring** — scored due-diligence questionnaires
   per vendor, feeding the risk tier automatically.
7. **Risk trend over time** — snapshot risk scores per month and chart the
   trend (currently only a point-in-time register).
8. **Splunk integration** — forward synthetic audit-log events to the
   Splunk SIEM integration project (sec_lab index) for HIPAA audit-control
   monitoring, following the same real-HEC pattern as SecureGRC.
9. **PostgreSQL option** — the SQL uses only standard syntax with `?`
   placeholders, so swapping SQLite for PostgreSQL is a small change.
10. **CSV import** — let a user import their own (synthetic) control and
    risk registers instead of only using the seed data.
