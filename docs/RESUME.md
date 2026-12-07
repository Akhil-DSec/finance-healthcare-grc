# Resume — Finance & Healthcare Compliance GRC Platform

Synthetic lab project. Fictional scenario ("Meridian Health & Capital").
No certification, audit result, or compliance status is claimed.

1. Built a sector-specific GRC platform (Python, Streamlit, SQLite) for
   financial services and healthcare, mapping 70 controls across HIPAA
   Security Rule, PCI DSS v4.0, GLBA, FFIEC, SOC 2, and NIST CSF 2.0.
2. Mapped 30 HIPAA controls to the 18 Security Rule standards (9
   administrative, 4 physical, 5 technical) with implementation status,
   evidence references, and documented gaps.
3. Mapped all 12 PCI DSS v4.0 requirements with cardholder data
   environment (CDE) scope notes; labelled the work a readiness review,
   not a QSA assessment.
4. Built a 20-risk register (ransomware on EHR, PHI breach, card skimming,
   wire fraud, BAA/vendor failure, cloud misconfiguration) with 1–5
   likelihood × impact scoring and inherent vs residual risk.
5. Implemented HIPAA Business Associate Agreement tracking: BAA required
   iff a vendor handles PHI; flagged 1 vendor with PHI and no signed BAA,
   plus 1 BAA expiring within 90 days.
6. Built audit and remediation tracking across 3 audits and 14 findings
   (11 open, remediation rate 21.4%), with due-date and overdue detection.
7. Delivered 5 reports (HIPAA gap, PCI DSS readiness, GLBA/FFIEC summary,
   executive summary, remediation status) as CSV, Markdown, and PDF
   (reportlab); verified with 53 passing pytest tests and a Streamlit
   HTTP 200 smoke test.
