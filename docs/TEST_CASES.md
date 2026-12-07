# Test Cases

53 pytest tests in 3 files. Run with `.venv/bin/python -m pytest tests/ -q`.

## tests/test_frameworks.py (14 tests)

| Test | What it checks |
|---|---|
| test_hipaa_has_18_standards | 18 standards: 9 administrative, 4 physical, 5 technical |
| test_hipaa_standard_refs_are_cfr_sections | Refs include 164.308(a)(1), 164.310(d)(1), 164.312(e)(1); no duplicates |
| test_hipaa_seed_has_30_controls | 30 HIPAA controls seeded |
| test_hipaa_controls_map_to_real_standards | Every HIPAA control ref is one of the 18 real standards |
| test_pci_has_12_requirements | 12 requirements numbered 1–12; names for Req 1, 3, 10, 12 checked |
| test_pci_seed_has_12_controls | 12 PCI controls, one per requirement (Req 1–12) |
| test_glba_has_9_elements | 9 GLBA Safeguards Rule elements |
| test_ffiec_has_8_domains | 8 FFIEC handbook domains |
| test_soc2_has_5_categories | 5 Trust Services Criteria categories |
| test_nist_csf_2_has_6_functions | 6 CSF 2.0 functions GV/ID/PR/DE/RS/RC |
| test_total_controls_is_70 | 30+12+9+8+5+6 = 70 controls |
| test_framework_progress_counts | HIPAA 19/30 (63.3%), PCI 8/12 (66.7%), GLBA 5/9 (55.6%) |
| test_gap_controls_only_partial_or_not_implemented | Gaps are only Partial/Not Implemented and each has a gap note |
| test_hipaa_gap_count | 11 HIPAA gaps |

## tests/test_risk_vendor_audit.py (24 tests)

Risk scoring: boundary values (1×1=1, 5×5=25, 3×4=12), out-of-range
rejection, severity bands (25/20 Critical, 19/12 High, 11/5 Medium, 4/1
Low), residual reduction with effectiveness, residual floored at 1 at
100% effectiveness, bad effectiveness rejected, risk-level labels.

Seeded risks: 20 risks, severity mix Critical 4 / High 12 / Medium 4 /
Low 0, mean inherent score 14.05, every risk has an owner and a valid
treatment.

BAA tracking: required only for PHI; compliant logic; seeded missing BAA
is exactly V-04 (Summit Medical Billing); expiring-soon flags V-06
(ClearPath, expires 2026-12-31) and none within 7 days; status summary
Signed 4 / Pending 1 / Not Required 2; tiers Critical 3 / High 3 /
Medium 1 / Low 0; no unapproved critical vendors; add_vendor rejects PHI
without a BAA and rejects bad BAA status.

Audits: finding creation (Open count goes 3→4 on A-01), bad severity
rejected, closing a finding sets status + completed_date, unknown finding
raises KeyError, seeded finding counts per audit (A-01: 3 Open/2 In
Progress/1 Closed; A-02: 3/1/1; A-03: 2/0/1), remediation rate 21.4%,
overdue detection as of 2027-02-01 (FND-01, FND-03 in; FND-06 closed and
FND-10 not due out).

## tests/test_policy_reports.py (15 tests)

Policies: 10 policies, 9 approved; none due for review as of 2026-12-07,
all 9 approved due by 2027-07-01; average acknowledgement 90.2%;
categories HIPAA 3 / General 6 / PCI DSS 1; bad status rejected.

Reports: all 5 reports defined and buildable, each carrying the synthetic
disclaimer and "not a compliance attestation"; HIPAA gap report says
"19 of 30" and names H-23; PCI readiness report labels itself NOT a QSA
assessment and says "8 of 12"; executive report says "20 risks" and
"11 open findings"; remediation report lists FND-01 and omits closed
FND-06; unknown report raises ValueError; CSV export has header + 20 risk
rows; PDF export creates a valid %PDF file > 1 KB; risk_rows adds
inherent_score and severity (R-01 = 20, Critical).
