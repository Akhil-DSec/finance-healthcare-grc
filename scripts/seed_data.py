"""Seed the SQLite database for the Finance & Healthcare Compliance GRC Platform.

Scenario: "Meridian Health & Capital" — a fictional combined health system
(community hospital + clinics) and community bank. Every company, person,
and figure is invented. All data is synthetic; no real PHI, cardholder
data, or PII. Run:  python scripts/seed_data.py [--db data/finance-healthcare-grc.db]
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database import connect, init_db

DEFAULT_DB = os.path.join(os.path.dirname(__file__), "..", "data", "finance-healthcare-grc.db")

# ---------------------------------------------------------------- HIPAA (30 controls, 18 standards)
HIPAA_CONTROLS = [
    ("H-01", "Annual enterprise risk analysis", "164.308(a)(1)", "Administrative",
     "Annual documented risk analysis covering ePHI systems, updated after major changes.",
     "CISO", "Implemented", "Risk analysis completed 2026-09; 14 risks documented.", ""),
    ("H-02", "Risk management plan with remediation tracking", "164.308(a)(1)", "Administrative",
     "Remediation plans for each risk-analysis finding, tracked to closure.",
     "GRC Manager", "Partially Implemented", "Plan exists; 3 of 14 remediation items past due.",
     "3 remediation items overdue; owners assigned, dates slipped."),
    ("H-03", "Sanction policy for workforce violations", "164.308(a)(1)", "Administrative",
     "Documented sanctions applied consistently for ePHI policy violations.",
     "HR Director", "Implemented", "Policy POL-02; 1 sanction applied in 2026.", ""),
    ("H-04", "Named security official (CISO)", "164.308(a)(2)", "Administrative",
     "Single accountable official for ePHI security program.",
     "CEO", "Implemented", "CISO appointed 2025-11; charter on file.", ""),
    ("H-05", "Workforce clearance and termination procedures", "164.308(a)(3)", "Administrative",
     "Background checks, role-based access provisioning, same-day access removal on termination.",
     "HR Director", "Implemented", "Checklist enforced; 0 terminations with lingering access in 2026.", ""),
    ("H-06", "Minimum-necessary access policy for ePHI", "164.308(a)(4)", "Administrative",
     "Access granted only to the ePHI needed for each role; quarterly access reviews.",
     "Privacy Officer", "Partially Implemented", "Policy exists; Q3 access review 62% complete.",
     "Q3 access review incomplete; 38% of role reviews outstanding."),
    ("H-07", "Security awareness training (all workforce)", "164.308(a)(5)", "Administrative",
     "Annual training plus phishing simulations; new-hire training within 30 days.",
     "CISO", "Implemented", "96% completion; 4 phishing simulations in 2026.", ""),
    ("H-08", "Password and login-alert reminders", "164.308(a)(5)", "Administrative",
     "Periodic reminders on password hygiene and reporting suspicious logins.",
     "IT Support Lead", "Implemented", "Monthly reminders; phishing-report rate rising.", ""),
    ("H-09", "Security incident response procedures", "164.308(a)(6)", "Administrative",
     "Documented incident identification, response, mitigation, and documentation procedures.",
     "SOC Lead", "Implemented", "Playbooks for ransomware, PHI breach, and EHR outage.", ""),
    ("H-10", "Breach notification workflow (45 CFR 164.400-414)", "164.308(a)(6)", "Administrative",
     "Risk assessment, individual/HHS/media notification timelines, and breach log.",
     "Privacy Officer", "Partially Implemented", "Workflow documented; no tabletop exercise run in 2026.",
     "Breach notification tabletop exercise not yet run."),
    ("H-11", "Contingency plan: data backup and disaster recovery", "164.308(a)(7)", "Administrative",
     "Backups of ePHI, tested disaster recovery plan, emergency-mode operations.",
     "Infrastructure Lead", "Implemented", "Daily backups; DR test passed 2026-08.", ""),
    ("H-12", "Emergency-mode operations plan", "164.308(a)(7)", "Administrative",
     "Procedures to continue critical care operations during EHR outage.",
     "Clinical Operations", "Partially Implemented", "Paper downtime forms exist; downtime drill overdue.",
     "EHR downtime drill overdue by 4 months."),
    ("H-13", "Periodic technical and non-technical evaluation", "164.308(a)(8)", "Administrative",
     "Annual evaluation of whether security policies meet Security Rule requirements.",
     "GRC Manager", "Implemented", "Evaluation completed 2026-10; gaps logged as findings.", ""),
    ("H-14", "Business Associate Agreements for all PHI vendors", "164.308(a)(9)", "Administrative",
     "Signed BAAs with every vendor handling PHI; annual BAA register review.",
     "Privacy Officer", "Partially Implemented", "6 of 7 PHI vendors signed; billing vendor BAA pending.",
     "Billing vendor BAA still pending signature (see vendor V-05)."),
    ("H-15", "Facility access controls (hospital + data centre)", "164.310(a)(1)", "Physical",
     "Badge access, visitor logs, and maintenance records for facilities holding ePHI.",
     "Facilities Manager", "Implemented", "Badge audit quarterly; visitor log complete.", ""),
    ("H-16", "Workstation use policy (clinical areas)", "164.310(b)", "Physical",
     "Rules for workstation use in patient areas, including screen privacy.",
     "Clinical Operations", "Implemented", "Policy POL-06; privacy screens on 90% of stations.", ""),
    ("H-17", "Workstation security: auto-lock and positioning", "164.310(c)", "Physical",
     "Automatic session lock after 10 minutes; screens positioned away from public view.",
     "IT Support Lead", "Partially Implemented", "Auto-lock enforced on 85% of workstations.",
     "15% of workstations (older imaging PCs) lack enforced auto-lock."),
    ("H-18", "Device and media disposal (secure destruction)", "164.310(d)(1)", "Physical",
     "Certified destruction of hard drives and media containing ePHI; disposal log.",
     "Infrastructure Lead", "Implemented", "Destruction certificates retained for 2026 disposals.", ""),
    ("H-19", "Device and media re-use (sanitisation before re-use)", "164.310(d)(1)", "Physical",
     "Wiping standard (NIST 800-88) before any device is re-used or donated.",
     "Infrastructure Lead", "Implemented", "Wipe log maintained; spot-check passed.", ""),
    ("H-20", "Unique user identification for ePHI access", "164.312(a)(1)", "Technical",
     "Unique user IDs; no shared clinical logins.",
     "Identity Lead", "Partially Implemented", "Shared logins remain on 3 legacy lab systems.",
     "3 legacy lab systems still use shared logins."),
    ("H-21", "Emergency access procedure (break-glass)", "164.312(a)(1)", "Technical",
     "Documented break-glass access with post-use review.",
     "Clinical Operations", "Implemented", "Break-glass used twice in 2026; both reviewed.", ""),
    ("H-22", "Automatic logoff (10-minute inactivity)", "164.312(a)(1)", "Technical",
     "Session termination after inactivity on systems containing ePHI.",
     "IT Support Lead", "Partially Implemented", "Enforced on EHR; not on legacy imaging systems.",
     "Legacy imaging systems lack automatic logoff."),
    ("H-23", "Encryption of ePHI at rest and in transit", "164.312(a)(1)", "Technical",
     "AES-256 at rest, TLS 1.2+ in transit for ePHI.",
     "Infrastructure Lead", "Partially Implemented", "EHR and cloud encrypted; 1 legacy archive unencrypted.",
     "Legacy archive server stores ePHI unencrypted at rest."),
    ("H-24", "Audit logging of ePHI access", "164.312(b)", "Technical",
     "Logs of access to ePHI, retained 6 years, reviewed weekly.",
     "SOC Lead", "Implemented", "SIEM ingests EHR audit logs; weekly review.", ""),
    ("H-25", "Audit log review and anomaly alerting", "164.312(b)", "Technical",
     "Alerting on bulk ePHI access and after-hours access patterns.",
     "SOC Lead", "Partially Implemented", "Bulk-access alerts live; after-hours rules still tuning.",
     "After-hours access alerting still in tuning; false positives high."),
    ("H-26", "Integrity controls (checksums / EHR audit trails)", "164.312(c)(1)", "Technical",
     "Mechanisms to detect unauthorised alteration or destruction of ePHI.",
     "Infrastructure Lead", "Implemented", "EHR audit trail enabled; backup integrity checks.", ""),
    ("H-27", "Multi-factor authentication for remote ePHI access", "164.312(d)", "Technical",
     "MFA required for VPN and remote EHR access.",
     "Identity Lead", "Implemented", "MFA enforced for all remote access since 2026-03.", ""),
    ("H-28", "MFA for privileged / administrative accounts", "164.312(d)", "Technical",
     "MFA required for all administrator accounts on ePHI systems.",
     "Identity Lead", "Partially Implemented", "MFA on 92% of admin accounts; 2 service accounts exempt.",
     "2 legacy service accounts lack MFA; compensating controls documented."),
    ("H-29", "Transmission security: secure messaging and email", "164.312(e)(1)", "Technical",
     "Encrypted email and secure messaging for ePHI; DLP on outbound mail.",
     "Infrastructure Lead", "Implemented", "Secure email gateway; DLP blocks unencrypted PHI.", ""),
    ("H-30", "Integrity controls on transmitted ePHI", "164.312(e)(1)", "Technical",
     "TLS and message-integrity checks for ePHI sent to external partners.",
     "Infrastructure Lead", "Implemented", "TLS enforced on all partner interfaces.", ""),
]

# ---------------------------------------------------------------- PCI DSS v4.0 (12 requirements)
PCI_CONTROLS = [
    ("P-01", "Network security controls (firewalls, segmentation)", "1",
     "CDE isolated from corporate network; firewall rules reviewed every 6 months.",
     "Network Lead", "Implemented", "Segmentation validated 2026-09; rule review current.", "CDE"),
    ("P-02", "Secure configurations (hardening standards)", "2",
     "Hardened baselines for all CDE components; vendor defaults changed.",
     "Infrastructure Lead", "Partially Implemented", "Baselines exist; 4 CDE hosts drifted from baseline.",
     "4 CDE hosts out of baseline compliance.", "CDE"),
    ("P-03", "Protect stored account data (tokenisation)", "3",
     "PAN tokenised at point of capture; no stored full PAN outside token vault.",
     "Payments Security Lead", "Implemented", "Tokenisation live; PAN storage scan clean.", "CDE"),
    ("P-04", "Strong cryptography in transit over public networks", "4",
     "TLS 1.2+ for all cardholder data transmission; certificate inventory maintained.",
     "Payments Security Lead", "Implemented", "TLS 1.2+ enforced; certs current.", "CDE"),
    ("P-05", "Anti-malware on all CDE systems", "5",
     "Anti-malware with current signatures on all systems in the CDE.",
     "SOC Lead", "Implemented", "Coverage 100% of CDE; definitions current.", "CDE"),
    ("P-06", "Patch management and secure development", "6",
     "Critical patches within 30 days; secure SDLC for payment applications.",
     "Infrastructure Lead", "Partially Implemented", "2 critical patches past 30-day window.",
     "2 critical patches overdue on payment servers.", "CDE"),
    ("P-07", "Least-privilege access to cardholder data", "7",
     "Access to CDE restricted by business need-to-know; quarterly review.",
     "Identity Lead", "Partially Implemented", "Review 70% complete; 6 stale accounts found.",
     "6 stale CDE accounts pending removal.", "CDE"),
    ("P-08", "Unique IDs and MFA for CDE access", "8",
     "Unique IDs for all CDE users; MFA for remote and admin access.",
     "Identity Lead", "Implemented", "MFA enforced for CDE admin and remote access.", "CDE"),
    ("P-09", "Physical access restriction to cardholder data", "9",
     "Badge access to rooms holding cardholder data; media handling procedures.",
     "Facilities Manager", "Implemented", "Badge logs reviewed monthly.", "CDE"),
    ("P-10", "Logging and monitoring of CDE access", "10",
     "All CDE access logged, time-synchronised, retained 12 months (3 months online).",
     "SOC Lead", "Implemented", "SIEM ingests CDE logs; daily review.", "CDE"),
    ("P-11", "Regular security testing (scans and penetration tests)", "11",
     "Quarterly internal/external vulnerability scans; annual penetration test.",
     "CISO", "Partially Implemented", "Q3 scans done; annual pen test scheduled, not yet run.",
     "Annual penetration test not yet performed.", "CDE"),
    ("P-12", "Information security policies and training", "12",
     "Annual security policy review; security awareness training for all staff.",
     "GRC Manager", "Implemented", "Policies reviewed 2026-10; training 94% complete.", "All"),
]

# ---------------------------------------------------------------- GLBA (9 elements) + FFIEC (8) + SOC 2 (5) + NIST (6)
GLBA_CONTROLS = [
    ("G-01", "Designated Qualified Individual (CISO) for information security program", "314.4(a)",
     "Named individual accountable for the GLBA information security program.", "CISO", "Implemented", "CISO designated; board reporting quarterly.", ""),
    ("G-02", "Risk assessment of customer information (NPI)", "314.4(b)",
     "Risk assessment covering reasonably foreseeable internal/external risks to NPI.", "GRC Manager", "Implemented", "Assessment completed 2026-09.", ""),
    ("G-03", "Access controls and data inventory for NPI", "314.4(c)",
     "Access controls limiting NPI access; inventory of systems holding NPI.", "Identity Lead", "Partially Implemented", "Inventory 85% complete; legacy loan system unmapped.", "Legacy loan system not yet in NPI inventory."),
    ("G-04", "Encryption of customer information in transit and at rest", "314.4(c)",
     "Encryption of NPI in transit and at rest, including on mobile devices.", "Infrastructure Lead", "Partially Implemented", "Encryption at rest on core banking; 1 legacy archive unencrypted.", "Legacy archive unencrypted at rest."),
    ("G-05", "Multi-factor authentication for system access", "314.4(c)",
     "MFA for anyone accessing customer information systems.", "Identity Lead", "Implemented", "MFA enforced for all NPI system access.", ""),
    ("G-06", "Secure development practices", "314.4(c)",
     "Secure SDLC and code review for internally developed applications.", "Dev Lead", "Implemented", "SDLC checklist enforced; code review on all releases.", ""),
    ("G-07", "Monitoring, logging, and testing of safeguards", "314.4(d)",
     "Continuous monitoring and periodic testing (incl. penetration testing) of safeguards.", "SOC Lead", "Partially Implemented", "Monitoring live; pen test scheduled, not yet run.", "Penetration test not yet performed."),
    ("G-08", "Service provider oversight (due diligence and contracts)", "314.4(f)",
     "Due diligence, contract security clauses, and periodic reassessment of service providers.", "Vendor Manager", "Partially Implemented", "6 of 7 vendors assessed; ATM servicer assessment overdue.", "ATM servicer reassessment overdue."),
    ("G-09", "Incident response plan and board reporting", "314.4(h)-(i)",
     "Written incident response plan; annual report to the board on the program.", "CISO", "Implemented", "IR plan tested 2026-06; board report delivered 2026-10.", ""),
]

FFIEC_CONTROLS = [
    ("F-01", "Information Security program (FFIEC IT Handbook)", "Information Security",
     "Information security program aligned to FFIEC examination expectations.", "CISO", "Implemented", "Program documented; exam-ready artefacts maintained.", ""),
    ("F-02", "Business continuity and disaster recovery", "Business Continuity Management",
     "BCP/DR plans for core banking and EHR, tested annually.", "Infrastructure Lead", "Implemented", "DR test passed 2026-08.", ""),
    ("F-03", "IT audit program (independent, risk-based)", "IT Audit",
     "Independent IT audit function with risk-based audit plan.", "Internal Audit", "Partially Implemented", "Audit plan exists; 1 of 3 planned audits deferred.", "1 planned IT audit deferred to 2027."),
    ("F-04", "IT governance and board oversight", "Management",
     "Board-level IT oversight, strategy, and risk appetite.", "CEO", "Implemented", "Board IT committee meets quarterly.", ""),
    ("F-05", "Secure development and acquisition controls", "Development and Acquisition",
     "Vendor selection, contract, and SDLC controls for acquired systems.", "Dev Lead", "Implemented", "Acquisition checklist used for last 2 purchases.", ""),
    ("F-06", "IT operations controls (change, backup, capacity)", "Operations",
     "Change management, backup, and capacity controls for production systems.", "Infrastructure Lead", "Implemented", "Change board meets weekly; backup success 99%.", ""),
    ("F-07", "Third-party / outsourcing risk management", "Outsourcing Technology Services / Third-Party Risk",
     "Due diligence, monitoring, and exit planning for technology service providers.", "Vendor Manager", "Partially Implemented", "Exit plans missing for 2 critical vendors.", "Exit plans missing for 2 critical vendors."),
    ("F-08", "Payment systems controls (ACH, wire, card)", "Retail and Wholesale Payment Systems",
     "Controls over ACH, wire transfer, and card payment processing.", "Payments Security Lead", "Partially Implemented", "Wire dual-approval live; ACH anomaly rules still tuning.", "ACH anomaly detection rules still tuning."),
]

SOC2_CONTROLS = [
    ("S-01", "Security: logical access and change management (CC)", "Security",
     "Logical access, change management, and system operations controls.", "CISO", "Implemented", "Controls operating; evidence collected quarterly.", ""),
    ("S-02", "Availability: monitoring and incident response", "Availability",
     "System monitoring, capacity planning, and incident response.", "Infrastructure Lead", "Implemented", "Uptime 99.9% (synthetic); monitoring live.", ""),
    ("S-03", "Processing Integrity: input validation and reconciliation", "Processing Integrity",
     "Input validation, processing controls, and reconciliations.", "Dev Lead", "Partially Implemented", "Reconciliations daily; 1 exception queue unreviewed.", "1 exception queue unreviewed for 3 weeks."),
    ("S-04", "Confidentiality: data classification and encryption", "Confidentiality",
     "Data classification, encryption, and confidential-data handling.", "CISO", "Partially Implemented", "Classification scheme exists; 40% of shares unclassified.", "40% of file shares unclassified."),
    ("S-05", "Privacy: notice, choice, and retention", "Privacy",
     "Privacy notice, consent/choice, retention, and disposal of personal information.", "Privacy Officer", "Implemented", "Notice published; retention schedule enforced.", ""),
]

NIST_CONTROLS = [
    ("N-01", "Govern: cybersecurity governance and risk strategy", "GV",
     "Governance, risk management strategy, and roles (NIST CSF 2.0 Govern).", "CISO", "Implemented", "Governance charter and risk appetite approved.", ""),
    ("N-02", "Identify: asset inventory and risk assessment", "ID",
     "Asset inventory and risk assessment (NIST CSF 2.0 Identify).", "GRC Manager", "Partially Implemented", "Inventory 90% complete; legacy systems unmapped.", "Legacy systems not yet in asset inventory."),
    ("N-03", "Protect: safeguards for data, identity, and platforms", "PR",
     "Protective controls: identity, data security, platform security.", "CISO", "Partially Implemented", "MFA and encryption broadly deployed; gaps logged.", "Gaps logged in HIPAA/PCI gap reports."),
    ("N-04", "Detect: continuous monitoring and anomaly detection", "DE",
     "Continuous monitoring, anomaly detection, and adverse-event analysis.", "SOC Lead", "Partially Implemented", "SIEM live; detection rules cover 6 of 8 priority scenarios.", "2 priority detection scenarios not yet built."),
    ("N-05", "Respond: incident response and mitigation", "RS",
     "Incident response planning, analysis, and mitigation.", "SOC Lead", "Implemented", "IR playbooks tested 2026-06.", ""),
    ("N-06", "Recover: recovery planning and improvements", "RC",
     "Recovery planning, execution, and post-incident improvement.", "Infrastructure Lead", "Implemented", "DR test passed; lessons-learned process in place.", ""),
]

# ---------------------------------------------------------------- Risks (20)
RISKS = [
    ("R-01", "Ransomware disrupts hospital EHR", "Ransomware encrypts the EHR, halting clinical operations and delaying care.", "Cyber", "Healthcare", "CISO", 4, 5, 0.45, "Mitigate", "Open", "2027-03-31", "Immutable backups, EHR segmentation, phishing-resistant MFA, tested DR runbook."),
    ("R-02", "PHI breach via compromised clinician credentials", "Stolen credentials used to access and exfiltrate patient records.", "Cyber", "Healthcare", "Privacy Officer", 4, 5, 0.50, "Mitigate", "Open", "2027-02-28", "MFA everywhere, impossible-travel alerting, bulk-access detection."),
    ("R-03", "Payment card skimming at branch terminals", "Skimming device or malware captures card data at ATMs or POS terminals.", "Fraud", "Finance", "Payments Security Lead", 3, 4, 0.60, "Mitigate", "Open", "2027-01-31", "Daily terminal inspection, anti-skimming hardware, transaction anomaly alerts."),
    ("R-04", "Wire fraud via business email compromise", "Fraudulent wire instructions sent after executive email compromise.", "Fraud", "Finance", "CISO", 4, 4, 0.55, "Mitigate", "Open", "2027-02-28", "Dual approval, callback verification, DMARC enforcement."),
    ("R-05", "Third-party failure: billing vendor breach", "Billing company breach exposes PHI and disrupts revenue cycle.", "Third Party", "Healthcare", "Vendor Manager", 3, 5, 0.35, "Transfer", "Open", "2027-03-31", "Signed BAA, vendor security assessment, cyber insurance, contingency billing."),
    ("R-06", "Cloud misconfiguration exposes PHI", "Public cloud storage bucket misconfigured, exposing patient records.", "Cyber", "Shared", "Cloud Lead", 3, 5, 0.50, "Mitigate", "Open", "2027-01-31", "CSPM scanning, IaC policy checks, public-access blocks."),
    ("R-07", "Insider snooping on patient records", "Staff access records of family members or public figures without a care reason.", "Insider", "Healthcare", "Privacy Officer", 4, 4, 0.40, "Mitigate", "Open", "2027-02-28", "Break-glass audits, VIP-record alerting, sanctions policy."),
    ("R-08", "ATM / network segmentation failure", "Flat network lets an ATM compromise reach the core banking system.", "Cyber", "Finance", "Network Lead", 3, 5, 0.55, "Mitigate", "Open", "2027-03-31", "Segmentation validation, firewall rule audit, ATM hardening."),
    ("R-09", "ACH fraud via compromised business banking", "Fraudulent ACH batches submitted through compromised business banking credentials.", "Fraud", "Finance", "Payments Security Lead", 3, 4, 0.50, "Mitigate", "Mitigating", "2027-02-28", "ACH anomaly rules, per-customer limits, MFA for business banking."),
    ("R-10", "Unencrypted legacy archive exposes ePHI", "Legacy archive server stores ePHI unencrypted; theft or breach exposes it.", "Cyber", "Healthcare", "Infrastructure Lead", 4, 5, 0.10, "Mitigate", "Open", "2027-01-31", "Encrypt archive or migrate to encrypted storage; interim access restriction."),
    ("R-11", "Shared logins on legacy lab systems", "Shared lab logins prevent attribution and allow unauthorised ePHI access.", "Access", "Healthcare", "Identity Lead", 4, 3, 0.20, "Mitigate", "Mitigating", "2027-04-30", "Replace shared logins with unique IDs; interim manual sign-out log."),
    ("R-12", "Vendor BAA gap: billing company without signed BAA", "PHI shared with billing vendor without a signed BAA — HIPAA violation exposure.", "Compliance", "Healthcare", "Privacy Officer", 3, 4, 0.15, "Mitigate", "Open", "2027-01-15", "Escalate to legal; suspend new PHI transfers until BAA signed."),
    ("R-13", "Phishing-led credential theft (workforce)", "Phishing email harvests workforce credentials for EHR or banking systems.", "Cyber", "Shared", "SOC Lead", 5, 4, 0.55, "Mitigate", "Open", "2027-02-28", "Phishing-resistant MFA, email filtering, monthly simulations."),
    ("R-14", "Patch delays on payment servers", "Critical patches past 30-day window leave payment systems exploitable.", "Cyber", "Finance", "Infrastructure Lead", 3, 4, 0.30, "Mitigate", "Open", "2027-01-31", "Emergency patch window; compensating WAF rules."),
    ("R-15", "EHR downtime without tested contingency plan", "EHR outage with untested downtime procedures delays care.", "Operational", "Healthcare", "Clinical Operations", 3, 5, 0.35, "Mitigate", "Open", "2027-03-31", "Quarterly downtime drills; paper-form kits at every ward."),
    ("R-16", "Regulatory examination findings (FFIEC/GLBA)", "Examination finds gaps in safeguards or third-party oversight.", "Compliance", "Finance", "GRC Manager", 3, 4, 0.60, "Mitigate", "Mitigating", "2027-06-30", "Pre-exam self-assessment; close overdue vendor reassessments."),
    ("R-17", "Data retention failure: records kept beyond schedule", "PHI and NPI retained beyond retention schedule, increasing breach exposure.", "Compliance", "Shared", "Privacy Officer", 3, 3, 0.45, "Mitigate", "Open", "2027-04-30", "Automated retention jobs; quarterly retention audit."),
    ("R-18", "Telehealth platform outage / insecure video", "Telehealth sessions interrupted or intercepted due to weak configuration.", "Cyber", "Healthcare", "Cloud Lead", 2, 4, 0.60, "Mitigate", "Open", "2027-03-31", "Vendor security review; encrypted video only; fallback phone consult."),
    ("R-19", "Insider fraud: employee-initiated wire", "Employee abuses wire authority for personal gain.", "Fraud", "Finance", "Internal Audit", 2, 5, 0.70, "Mitigate", "Mitigating", "2027-02-28", "Segregation of duties, dual control, transaction monitoring."),
    ("R-20", "Breach notification failure", "Delayed or missed breach notification to individuals and HHS.", "Compliance", "Healthcare", "Privacy Officer", 2, 5, 0.40, "Mitigate", "Open", "2027-03-31", "Breach notification tabletop exercise; notification templates."),
]

# ---------------------------------------------------------------- Audits + findings
AUDITS = [
    ("A-01", "HIPAA Security Rule Gap Assessment", "HIPAA", "All 18 Security Rule standards across hospital and clinics",
     "Internal Audit (synthetic)", "2026-10-01", "2026-10-31", "Completed", "Gap assessment — internal review, not an external audit",
     "Identified 6 findings; 3 closed, 3 open."),
    ("A-02", "PCI DSS v4.0 Readiness Assessment", "PCI DSS", "Cardholder data environment (CDE): terminals, payment servers, network segmentation",
     "Internal Audit (synthetic)", "2026-11-01", "2026-11-30", "Completed", "READINESS review — NOT an assessment by a Qualified Security Assessor (QSA)",
     "Identified 5 findings; 1 closed, 4 open. No ROC, no AOC, no QSA involvement."),
    ("A-03", "Third-Party Vendor Security Audit", "FFIEC / GLBA", "7 vendors: BAA status, assessments, contracts, exit plans",
     "Vendor Manager (synthetic)", "2026-11-15", "2026-12-05", "In Progress", "Internal vendor audit",
     "Identified 3 findings; 1 closed, 2 open."),
]

FINDINGS = [
    ("FND-01", "A-01", "Legacy archive stores ePHI unencrypted", "Archive server holds ePHI at rest without encryption.", "Critical", "Infrastructure Lead", "Open", "2027-01-31", "Encrypt archive or migrate to encrypted storage.", ""),
    ("FND-02", "A-01", "Shared logins on legacy lab systems", "3 lab systems use shared logins; access cannot be attributed.", "High", "Identity Lead", "In Progress", "2027-04-30", "Deploy unique IDs; interim manual sign-out log.", ""),
    ("FND-03", "A-01", "BAA pending for billing vendor", "Billing vendor processes PHI without a signed BAA.", "High", "Privacy Officer", "Open", "2027-01-15", "Legal escalation; suspend new PHI transfers until signed.", ""),
    ("FND-04", "A-01", "Access review 62% complete", "Quarterly minimum-necessary access review incomplete.", "Medium", "Privacy Officer", "In Progress", "2027-01-31", "Complete remaining 38% of role reviews.", ""),
    ("FND-05", "A-01", "Breach notification tabletop not run", "No breach notification exercise in 2026.", "Medium", "Privacy Officer", "Open", "2027-03-31", "Schedule and run tabletop exercise.", ""),
    ("FND-06", "A-01", "Workstation auto-lock missing on imaging PCs", "15% of workstations lack enforced auto-lock.", "Low", "IT Support Lead", "Closed", "2026-12-01", "Auto-lock enforced via group policy.", "2026-11-20"),
    ("FND-07", "A-02", "Critical patches overdue on payment servers", "2 critical patches past 30-day window.", "High", "Infrastructure Lead", "Open", "2027-01-31", "Apply patches in emergency window.", ""),
    ("FND-08", "A-02", "4 CDE hosts drifted from hardening baseline", "Configuration drift on 4 cardholder data environment hosts.", "High", "Infrastructure Lead", "Open", "2027-02-28", "Re-baseline hosts; enable drift alerting.", ""),
    ("FND-09", "A-02", "6 stale CDE accounts pending removal", "Access review found 6 accounts with no business need.", "Medium", "Identity Lead", "In Progress", "2027-01-31", "Remove stale accounts; automate deprovisioning.", ""),
    ("FND-10", "A-02", "Annual penetration test not yet performed", "PCI DSS Req 11 requires annual penetration testing.", "Medium", "CISO", "Open", "2027-03-31", "Engage tester; scope CDE internal and external.", ""),
    ("FND-11", "A-02", "Payment application logging gaps", "One payment application does not log admin actions to the SIEM.", "Low", "SOC Lead", "Closed", "2026-12-15", "Forwarded admin logs to SIEM.", "2026-12-10"),
    ("FND-12", "A-03", "ATM servicer reassessment overdue", "Annual reassessment of ATM servicer not completed.", "High", "Vendor Manager", "Open", "2027-02-28", "Complete reassessment questionnaire and review.", ""),
    ("FND-13", "A-03", "Exit plans missing for 2 critical vendors", "No documented exit/transition plan for cloud provider and EHR vendor.", "Medium", "Vendor Manager", "Open", "2027-04-30", "Draft exit plans with data-export and transition steps.", ""),
    ("FND-14", "A-03", "Vendor contract lacks security SLA", "Telehealth vendor contract has no security SLA or breach notice clause.", "Low", "Vendor Manager", "Closed", "2026-12-20", "Contract amended at renewal.", "2026-12-18"),
]

# ---------------------------------------------------------------- Vendors (7)
VENDORS = [
    ("V-01", "MeridianCare EHR Systems (fictional)", "Electronic health record (EHR)", "PHI", "Signed", "2027-06-30", "Critical", "Completed", "Approved"),
    ("V-02", "NorthStar Payment Processing (fictional)", "Card payment processing", "Cardholder Data", "Not Required", "", "Critical", "Completed", "Approved"),
    ("V-03", "Cascade Cloud Hosting (fictional)", "Cloud infrastructure (EHR + banking apps)", "PHI", "Signed", "2027-03-15", "Critical", "Completed", "Approved"),
    ("V-04", "Summit Medical Billing (fictional)", "Medical billing and revenue cycle", "PHI", "Pending Signature", "", "High", "In Progress", "Conditional"),
    ("V-05", "Atlas ATM Services (fictional)", "ATM installation and maintenance", "Cardholder Data", "Not Required", "", "High", "Overdue", "Approved"),
    ("V-06", "ClearPath Collections (fictional)", "Debt collection for patient accounts", "PHI", "Signed", "2026-12-31", "Medium", "Completed", "Approved"),
    ("V-07", "TeleVisit Health (fictional)", "Telehealth video platform", "PHI", "Signed", "2027-09-30", "High", "Completed", "Approved"),
]

# ---------------------------------------------------------------- Policies (10)
POLICIES = [
    ("POL-01", "HIPAA Privacy Policy", "HIPAA", "Privacy Officer", "3.2", "Approved", "2027-06-30", "Board", 96.0,
     "Uses and disclosures of PHI, patient rights, minimum necessary standard."),
    ("POL-02", "HIPAA Security Policy", "HIPAA", "CISO", "2.5", "Approved", "2027-06-30", "Board", 94.0,
     "Administrative, physical, and technical safeguards for ePHI."),
    ("POL-03", "Acceptable Use Policy", "General", "CISO", "2.0", "Approved", "2027-05-31", "CISO", 92.0,
     "Acceptable use of systems, email, internet, and devices."),
    ("POL-04", "Incident Response Plan", "General", "SOC Lead", "4.1", "Approved", "2027-04-30", "CISO", 88.0,
     "Incident identification, containment, eradication, recovery, and lessons learned."),
    ("POL-05", "HIPAA Breach Notification Procedure", "HIPAA", "Privacy Officer", "1.8", "Approved", "2027-03-31", "Privacy Officer", 90.0,
     "Breach risk assessment and notification to individuals, HHS, and media (45 CFR 164.400-414)."),
    ("POL-06", "Payment Card Handling Policy", "PCI DSS", "Payments Security Lead", "2.2", "Approved", "2027-05-31", "CISO", 91.0,
     "Handling, storage, and transmission of cardholder data; no PAN in email or tickets."),
    ("POL-07", "Data Retention and Disposal Policy", "General", "Privacy Officer", "1.5", "Approved", "2027-06-30", "CISO", 85.0,
     "Retention schedules for PHI, NPI, and cardholder data; secure disposal."),
    ("POL-08", "Third-Party Risk Management Policy", "General", "Vendor Manager", "1.9", "Approved", "2027-04-30", "CISO", 87.0,
     "Vendor due diligence, BAA requirements, assessments, and exit planning."),
    ("POL-09", "Remote Access and MFA Policy", "General", "Identity Lead", "1.4", "Under Review", "2027-01-31", "", 0.0,
     "MFA for remote access; phishing-resistant authentication for privileged users."),
    ("POL-10", "Business Continuity and Disaster Recovery Policy", "General", "Infrastructure Lead", "2.0", "Approved", "2027-06-30", "CISO", 89.0,
     "BCP/DR planning, testing, and emergency-mode operations."),
]


def seed(db_path: str, reset: bool = False) -> dict:
    db_path = os.path.abspath(db_path)
    if reset and os.path.exists(db_path):
        os.remove(db_path)
    conn = init_db(db_path)
    counts = {}

    for row in HIPAA_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "HIPAA", row[2], row[4], row[5], row[6], "", row[7], row[8], "2026-10-15"))
    for row in PCI_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "PCI DSS", f"Req {row[2]}", row[3], row[4], row[5], "", row[6], "CDE scope: " + row[7], "2026-11-15"))
    for row in GLBA_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "GLBA", row[2], row[3], row[4], row[5], "", row[6], row[7], "2026-09-20"))
    for row in FFIEC_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "FFIEC", row[2], row[3], row[4], row[5], "", row[6], row[7], "2026-10-20"))
    for row in SOC2_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "SOC 2", row[2], row[3], row[4], row[5], "", row[6], row[7], "2026-10-25"))
    for row in NIST_CONTROLS:
        conn.execute(
            "INSERT OR REPLACE INTO controls VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (row[0], row[1], "NIST CSF", row[2], row[3], row[4], row[5], "", row[6], row[7], "2026-10-25"))
    counts["controls"] = conn.execute("SELECT COUNT(*) FROM controls").fetchone()[0]

    for r in RISKS:
        conn.execute("INSERT OR REPLACE INTO risks VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", r)
    counts["risks"] = len(RISKS)

    for a in AUDITS:
        conn.execute("INSERT OR REPLACE INTO audits VALUES (?,?,?,?,?,?,?,?,?,?)", a)
    counts["audits"] = len(AUDITS)

    for f in FINDINGS:
        conn.execute("INSERT OR REPLACE INTO findings VALUES (?,?,?,?,?,?,?,?,?,?)", f)
    counts["findings"] = len(FINDINGS)

    for v in VENDORS:
        conn.execute("INSERT OR REPLACE INTO vendors VALUES (?,?,?,?,?,?,?,?,?)", v)
    counts["vendors"] = len(VENDORS)

    for p in POLICIES:
        conn.execute("INSERT OR REPLACE INTO policies VALUES (?,?,?,?,?,?,?,?,?,?)", p)
    counts["policies"] = len(POLICIES)

    conn.commit()
    conn.close()
    return counts


if __name__ == "__main__":
    db = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else DEFAULT_DB
    print(seed(db, reset=True))
