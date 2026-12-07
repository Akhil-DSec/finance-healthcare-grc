# Interview Prep — Finance & Healthcare Compliance GRC Platform

## Resume bullet

Built a sector-specific GRC platform for financial services and healthcare
(Python, Streamlit, SQLite) mapping 70 controls across HIPAA Security Rule,
PCI DSS v4.0, GLBA, FFIEC, SOC 2, and NIST CSF 2.0 for a fictional
health-system/community-bank scenario, with a 20-risk register, BAA
tracking, audit remediation, and CSV/Markdown/PDF reporting — 53 pytest
tests passing, all data synthetic.

## GitHub description

Sector-specific GRC platform for finance & healthcare: HIPAA, PCI DSS v4.0,
GLBA/FFIEC, SOC 2, NIST CSF 2.0 — 70 controls, 20 risks, BAA tracking,
audit remediation, PDF reports. Synthetic data only; no compliance claims.

## 2-minute walkthrough

"I built a GRC platform for a fictional combined health system and
community bank — Meridian Health & Capital — because finance and healthcare
have overlapping but different compliance regimes. It maps 70 controls
across six frameworks: 30 HIPAA Security Rule controls against the 18 real
standards, all 12 PCI DSS v4.0 requirements, plus GLBA, FFIEC, SOC 2, and
NIST CSF 2.0. There's a 20-risk register with likelihood-times-impact
scoring, vendor tracking including HIPAA BAAs, three audits with 14
findings and remediation tracking, and reports in CSV, Markdown, and PDF.
Everything is synthetic — no real PHI or cardholder data — and the PCI
work is labelled a readiness review, not a QSA assessment. 53 pytest tests
pass, and the Streamlit app returns HTTP 200."

## 5-minute walkthrough

The 2-minute version, plus:

"The framework module is the heart of it. HIPAA has 18 standards across
administrative, physical, and technical safeguards, and my tests enforce
that every seeded HIPAA control maps to one of those 18 real CFR
references. PCI DSS v4.0 has exactly 12 requirements with their official
names — the tests check that too. Risk scoring is 1–5 likelihood times
impact for an inherent score of 1–25, and residual score reduces it by
control effectiveness, floored at 1 so an open risk never scores zero.
Vendor tracking encodes the actual rule: a BAA is required if and only if
the vendor handles PHI — the seed data has one vendor, the billing
company, handling PHI without a signed BAA, and the app flags it in red.
The audit module tracks findings to closure and computes a remediation
rate — 21.4% in the seed data, 3 of 14 closed. Reports are generated from
the live database, so nothing is hard-coded, and every report carries a
disclaimer that it's synthetic and not an attestation."

## 10-minute walkthrough

The 5-minute version, plus a live demo:

1. Dashboard — show framework implementation percentages (HIPAA 63.3%,
   PCI 66.7%) and the risk severity mix (4 Critical, 12 High, 4 Medium).
2. Frameworks tab — open HIPAA, show the 18 standards grouped by
   safeguard type, then a gap control (H-23: unencrypted legacy archive).
3. Risk Register — filter to Healthcare, show the ransomware-on-EHR risk
   (4×5 = 20, Critical) and its mitigation plan.
4. Vendors & BAAs — show the missing-BAA alert for the billing vendor and
   the BAA expiring 2026-12-31 for the collections agency.
5. Reports — generate the HIPAA gap report, download the CSV, and show a
   PDF.
6. Tests — run pytest live (53 passing) and point to the boundary tests
   for risk scoring and BAA logic.

## Q&A (25)

**1. Why build a sector-specific GRC instead of a generic one?**
Finance and healthcare share GRC mechanics but have different regulators,
different sensitive data (PHI vs NPI vs cardholder data), and different
obligations — HIPAA BAAs have no finance equivalent, and PCI DSS scope
(CDE) has no healthcare equivalent. A sector platform shows I understand
those differences.

**2. What is the HIPAA Security Rule, in one minute?**
45 CFR Part 164 Subpart C. It requires covered entities to protect
electronic PHI with administrative, physical, and technical safeguards —
18 standards in total. Administrative covers risk analysis, workforce,
training, incident response, contingency planning, and BAAs. Physical
covers facility and workstation controls. Technical covers access control,
audit controls, integrity, authentication, and transmission security.

**3. How many HIPAA Security Rule standards are there, and how did you map them?**
18: 9 administrative (164.308), 4 physical (164.310), 5 technical
(164.312). I seeded 30 controls across those 18 standards, and a test
asserts every control's reference is one of the 18 real CFR sections.

**4. What is a BAA, and when is one required?**
A Business Associate Agreement is a contract required under 45 CFR
164.502(e) when a covered entity shares PHI with a business associate —
a vendor that creates, receives, maintains, or transmits PHI on its
behalf. My vendor module encodes exactly that: BAA required iff the
vendor handles PHI.

**5. Walk me through your BAA gap in the seed data.**
Summit Medical Billing processes PHI but its BAA is "Pending Signature".
The app flags it in red on the Vendors page, and there's a matching audit
finding (FND-03, High, due 2027-01-15) and a risk (R-12) with a mitigation
plan: legal escalation and suspending new PHI transfers until signed.

**6. What is the HIPAA breach notification rule?**
45 CFR 164.400–414: after discovering a breach of unsecured PHI, a
covered entity must assess the risk, then notify affected individuals
without unreasonable delay (within 60 days), notify HHS, and notify
prominent media if more than 500 residents of a state are affected. My
project includes a breach notification workflow policy and a tabletop
exercise gap (FND-05).

**7. Name the 12 PCI DSS v4.0 requirements.**
1 network security controls, 2 secure configurations, 3 protect stored
account data, 4 strong cryptography in transit, 5 anti-malware, 6 secure
systems/software, 7 restrict access by need to know, 8 identify and
authenticate users, 9 restrict physical access, 10 log and monitor,
11 test security regularly, 12 policies and programs. All 12 are mapped
in the app with their official names.

**8. What is the cardholder data environment (CDE)?**
The people, processes, and technology that store, process, or transmit
cardholder data or sensitive authentication data — plus anything that can
affect their security. PCI scope is defined by the CDE; my controls carry
a CDE scope note, and segmentation (Req 1) is what keeps the CDE small.

**9. Why do you label the PCI work a "readiness" review?**
Because a real PCI DSS assessment is done by a Qualified Security
Assessor (QSA) and produces a Report on Compliance and Attestation of
Compliance. I am not a QSA, this is a lab, and claiming otherwise would
be dishonest. The app and reports say so explicitly.

**10. What is GLBA and the Safeguards Rule?**
The Gramm-Leach-Bliley Act requires financial institutions to protect
customers' nonpublic personal information. The Safeguards Rule (16 CFR
Part 314) requires a written information security program: designate a
qualified individual, assess risk, implement safeguards (access controls,
encryption, MFA), test them, oversee service providers, train staff, and
have an incident response plan.

**11. What is FFIEC, and what does its IT Examination Handbook cover?**
The Federal Financial Institutions Examination Council sets examination
standards for US banks. Its IT Examination Handbook has booklets on
information security, business continuity, IT audit, management,
development and acquisition, operations, outsourcing, and payment
systems. I mapped 8 controls to those domains.

**12. How does SOC 2 relate to this project?**
SOC 2 is an AICPA attestation framework based on Trust Services Criteria:
Security (mandatory), Availability, Processing Integrity, Confidentiality,
Privacy. I mapped 5 controls, one per category, so the platform shows
how a vendor's SOC 2 posture fits into third-party risk.

**13. How does NIST CSF 2.0 fit in?**
CSF 2.0 (Feb 2024) has six functions: Govern, Identify, Protect, Detect,
Respond, Recover. I use it as the cross-cutting spine — each framework's
controls roll up to CSF functions, so a control gap in HIPAA can be
discussed in CSF terms with any team.

**14. How does your risk scoring work?**
Likelihood 1–5 × impact 1–5 = inherent score 1–25. Residual =
round(inherent × (1 − control effectiveness)), floored at 1. Severity
bands: Critical ≥ 20, High 12–19, Medium 5–11, Low 1–4. The seed data's
mean inherent score is 14.05 across 20 risks.

**15. Why floor the residual score at 1?**
Because a risk that is still open has not disappeared. Scoring it 0
would hide it from the register. The floor is tested.

**16. Give me a healthcare scenario and how the platform handles it.**
Ransomware encrypts the EHR (R-01, 4×5 = 20, Critical). The platform
links it to HIPAA contingency-plan controls (H-11, H-12), the incident
response policy, and the breach notification workflow. If PHI was
exfiltrated, the breach notification procedure (POL-05) and the 60-day
clock apply. The audit findings on the unencrypted archive (FND-01)
show why the blast radius was large.

**17. Give me a finance scenario.**
Business email compromise leads to a fraudulent wire (R-04, 4×4 = 16,
High). Mitigation: dual approval, callback verification, DMARC. The
platform links it to FFIEC payment-systems controls (F-08) and the wire
fraud risk's treatment plan, plus GLBA incident response (G-09).

**18. What is the difference between inherent and residual risk, with an example?**
Inherent is the risk before controls: phishing-led credential theft is
5×4 = 20 (Critical). With MFA and email filtering at 55% effectiveness,
residual is 20 × 0.45 = 9 (Medium). The register shows both so
leadership sees what controls are actually buying.

**19. How do you track remediation?**
Findings have owners, due dates, and corrective actions. Closing a
finding requires a completed date. Remediation rate = closed ÷ total
(21.4% in seed data). Overdue findings are computed against a date —
as of 2027-02-01, FND-01 and FND-03 are overdue.

**20. How did you verify the framework mappings are accurate?**
Tests assert structural facts that come from the standards themselves:
18 HIPAA standards with the right CFR refs, 12 PCI requirements numbered
1–12 with official names, 9 GLBA elements, 8 FFIEC domains, 5 SOC 2
categories, 6 NIST functions. If a mapping were wrong, a test fails.

**21. What did you deliberately NOT do?**
No login (auth lives in SecureGRC), no real data, no fabricated
screenshots, no claim of compliance or certification, no QSA assessment.
The LIMITATIONS.md file lists all of it.

**22. How is this different from SecureGRC?**
SecureGRC is a generic GRC platform with auth, RBAC, and a Splunk HEC
integration. This project is sector-specific: HIPAA/PCI/GLBA/FFIEC content,
BAA tracking, and finance/healthcare scenarios. They complement each other.

**23. What would you add next?**
Auth/RBAC ported from SecureGRC, charts embedded in the PDF reports, a
breach-notification decision-tree simulator, and NYDFS 23 NYCRR 500
mappings for New York financial institutions.

**24. How would you explain this project to a non-technical hiring manager?**
"It's a dashboard that helps a hospital and a bank see, in one place,
which security rules they follow, which they don't, what their biggest
risks are, and who's fixing them — built with realistic but completely
made-up data so nothing real is ever at risk."

**25. What was the hardest part?**
Getting the framework content right without copying the standards or
inventing details. Every HIPAA control had to map to a real CFR section,
every PCI control to a real requirement, and every number in the docs had
to come from an actual test run or database query — nothing asserted
without evidence.
