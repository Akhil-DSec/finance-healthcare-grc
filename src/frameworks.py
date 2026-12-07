"""Framework definitions for the Finance & Healthcare Compliance GRC Platform.

All framework text is a paraphrase/summary of the public standards for
lab mapping purposes. Versions are labelled explicitly:

- HIPAA Security Rule, 45 CFR Part 164 Subpart C (administrative, physical,
  technical safeguards). Standard numbers cite the CFR section.
- PCI DSS v4.0 (March 2022) — 12 requirements, official requirement names.
- GLBA Safeguards Rule, 16 CFR Part 314 (as amended 2021, effective 2023).
- FFIEC IT Examination Handbook — booklet domains.
- SOC 2 Trust Services Criteria (2017, with 2022 revisions).
- NIST Cybersecurity Framework (CSF) 2.0 (February 2024).

Nothing here claims certification, audit results, or compliance status.
"""

HIPAA_VERSION = "HIPAA Security Rule, 45 CFR Part 164 Subpart C"
PCI_VERSION = "PCI DSS v4.0 (March 2022)"
GLBA_VERSION = "GLBA Safeguards Rule, 16 CFR Part 314 (2021 amendments)"
FFIEC_VERSION = "FFIEC IT Examination Handbook (booklet domains)"
SOC2_VERSION = "SOC 2 Trust Services Criteria (2017, rev. 2022)"
NIST_VERSION = "NIST Cybersecurity Framework (CSF) 2.0 (February 2024)"

# --- HIPAA Security Rule safeguards -------------------------------------
# 18 standards: 9 administrative (164.308), 4 physical (164.310), 5 technical (164.312)
HIPAA_SAFEGUARDS = {
    "Administrative": [
        ("164.308(a)(1)", "Security Management Process"),
        ("164.308(a)(2)", "Assigned Security Responsibility"),
        ("164.308(a)(3)", "Workforce Security"),
        ("164.308(a)(4)", "Information Access Management"),
        ("164.308(a)(5)", "Security Awareness and Training"),
        ("164.308(a)(6)", "Security Incident Procedures"),
        ("164.308(a)(7)", "Contingency Plan"),
        ("164.308(a)(8)", "Evaluation"),
        ("164.308(a)(9)", "Business Associate Contracts and Other Arrangements"),
    ],
    "Physical": [
        ("164.310(a)(1)", "Facility Access Controls"),
        ("164.310(b)", "Workstation Use"),
        ("164.310(c)", "Workstation Security"),
        ("164.310(d)(1)", "Device and Media Controls"),
    ],
    "Technical": [
        ("164.312(a)(1)", "Access Control"),
        ("164.312(b)", "Audit Controls"),
        ("164.312(c)(1)", "Integrity"),
        ("164.312(d)", "Person or Entity Authentication"),
        ("164.312(e)(1)", "Transmission Security"),
    ],
}

HIPAA_SAFEGUARD_COUNT = 18  # 9 administrative + 4 physical + 5 technical


def hipaa_standard_refs():
    """All 18 HIPAA Security Rule standard references, e.g. '164.308(a)(1)'."""
    return [ref for group in HIPAA_SAFEGUARDS.values() for ref, _ in group]


# --- PCI DSS v4.0: 12 requirements, official names ------------------------
PCI_REQUIREMENTS = [
    (1, "Install and Maintain Network Security Controls"),
    (2, "Apply Secure Configurations to All System Components"),
    (3, "Protect Stored Account Data"),
    (4, "Protect Cardholder Data with Strong Cryptography During Transmission over Open, Public Networks"),
    (5, "Protect All Systems and Networks from Malicious Software"),
    (6, "Develop and Maintain Secure Systems and Software"),
    (7, "Restrict Access to System Components and Cardholder Data by Business Need to Know"),
    (8, "Identify Users and Authenticate Access to System Components"),
    (9, "Restrict Physical Access to Cardholder Data"),
    (10, "Log and Monitor All Access to System Components and Cardholder Data"),
    (11, "Test Security of Systems and Networks Regularly"),
    (12, "Support Information Security with Organizational Policies and Programs"),
]

# --- GLBA Safeguards Rule elements ----------------------------------------
GLBA_ELEMENTS = [
    ("314.4(a)", "Designate a Qualified Individual"),
    ("314.4(b)", "Risk Assessment"),
    ("314.4(c)", "Design and Implement Safeguards (access controls, data inventory, encryption, secure development, MFA)"),
    ("314.4(d)", "Regularly Test or Monitor Safeguards"),
    ("314.4(e)", "Employee Training"),
    ("314.4(f)", "Oversee Service Providers"),
    ("314.4(g)", "Evaluate and Adjust the Information Security Program"),
    ("314.4(h)", "Incident Response Plan"),
    ("314.4(i)", "Report to the Board of Directors"),
]

# --- FFIEC IT Examination Handbook domains --------------------------------
FFIEC_DOMAINS = [
    "Information Security",
    "Business Continuity Management",
    "IT Audit",
    "Management",
    "Development and Acquisition",
    "Operations",
    "Outsourcing Technology Services / Third-Party Risk",
    "Retail and Wholesale Payment Systems",
]

# --- SOC 2 Trust Services Criteria categories ------------------------------
SOC2_CATEGORIES = {
    "Security": "Common Criteria (CC) — the mandatory baseline category",
    "Availability": "System availability for operation and use",
    "Processing Integrity": "Complete, valid, accurate, timely, authorized processing",
    "Confidentiality": "Protection of information designated confidential",
    "Privacy": "Personal information collected, used, retained, disclosed, disposed",
}

# --- NIST CSF 2.0 ----------------------------------------------------------
NIST_FUNCTIONS = {
    "GV": "Govern",
    "ID": "Identify",
    "PR": "Protect",
    "DE": "Detect",
    "RS": "Respond",
    "RC": "Recover",
}

FRAMEWORKS = {
    "HIPAA": {"version": HIPAA_VERSION, "owner": "Chief Privacy & Security Officer"},
    "PCI DSS": {"version": PCI_VERSION, "owner": "Payments Security Lead"},
    "GLBA": {"version": GLBA_VERSION, "owner": "Chief Information Security Officer"},
    "FFIEC": {"version": FFIEC_VERSION, "owner": "Chief Information Security Officer"},
    "SOC 2": {"version": SOC2_VERSION, "owner": "GRC Manager"},
    "NIST CSF": {"version": NIST_VERSION, "owner": "GRC Manager"},
}


def framework_progress(controls):
    """Return {framework: (implemented, total, pct)} from a list of control rows/dicts."""
    out = {}
    for c in controls:
        fw = c["framework"] if isinstance(c, dict) else c[2]
        status = c["implementation_status"] if isinstance(c, dict) else c[5]
        done, total, _pct = out.get(fw, (0, 0, 0.0))
        total += 1
        if status in ("Implemented", "Implemented - Effective"):
            done += 1
        out[fw] = (done, total, round(100.0 * done / total, 1) if total else 0.0)
    return out


def gap_controls(controls, frameworks=None):
    """Controls not fully implemented (Partially Implemented or Not Implemented)."""
    gaps = [c for c in controls if c["implementation_status"] in ("Partially Implemented", "Not Implemented")]
    if frameworks:
        gaps = [c for c in gaps if c["framework"] in frameworks]
    return gaps
