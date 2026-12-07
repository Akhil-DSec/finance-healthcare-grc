"""Data models for the Finance & Healthcare Compliance GRC Platform.

All entities are plain dataclasses. Persistence lives in src/database.py.
All data is synthetic and fictional; no real PHI, cardholder data, or PII.
"""
from __future__ import annotations

from dataclasses import dataclass, field

IMPLEMENTATION_STATUSES = ("Implemented", "Implemented - Effective",
                            "Partially Implemented", "Not Implemented", "Planned")
RISK_STATUSES = ("Open", "Mitigating", "Accepted", "Closed")
TREATMENTS = ("Mitigate", "Transfer", "Avoid", "Accept")
SEVERITIES = ("Critical", "High", "Medium", "Low")
FINDING_STATUSES = ("Open", "In Progress", "Closed", "Overdue")
BAA_STATUSES = ("Signed", "Pending Signature", "Expired", "Not Required", "Under Review")
POLICY_STATUSES = ("Approved", "Under Review", "Draft", "Expired")


@dataclass
class Control:
    id: str
    title: str
    framework: str
    framework_ref: str
    description: str = ""
    owner: str = ""
    implementation_status: str = "Planned"
    effectiveness: str = ""
    evidence_ref: str = ""
    gap: str = ""
    last_assessed: str = ""


@dataclass
class Risk:
    id: str
    title: str
    description: str = ""
    category: str = ""
    sector: str = ""  # Healthcare | Finance | Shared
    owner: str = ""
    likelihood: int = 1
    impact: int = 1
    control_effectiveness: float = 0.0  # 0.0 - 1.0
    treatment: str = "Mitigate"
    status: str = "Open"
    due_date: str = ""
    mitigation_plan: str = ""

    @property
    def inherent(self) -> int:
        from src.risk import inherent_score
        return inherent_score(self.likelihood, self.impact)

    @property
    def residual(self) -> int:
        from src.risk import residual_score
        return residual_score(self.likelihood, self.impact, self.control_effectiveness)


@dataclass
class Audit:
    id: str
    title: str
    framework: str = ""
    scope: str = ""
    auditor: str = ""
    start_date: str = ""
    end_date: str = ""
    status: str = "Planned"
    assessment_type: str = ""  # e.g. "READINESS (not a QSA assessment)"
    notes: str = ""


@dataclass
class Finding:
    id: str
    audit_id: str
    title: str
    description: str = ""
    severity: str = "Medium"
    owner: str = ""
    status: str = "Open"
    due_date: str = ""
    corrective_action: str = ""
    completed_date: str = ""


@dataclass
class Vendor:
    id: str
    name: str
    service: str = ""
    data_handled: str = ""  # PHI | Cardholder Data | NPI | None
    baa_status: str = "Not Required"
    baa_expiry: str = ""
    risk_tier: str = "Medium"  # Critical | High | Medium | Low
    assessment_status: str = "Not Started"
    approval_status: str = "Pending"


@dataclass
class Policy:
    id: str
    title: str
    category: str = ""
    owner: str = ""
    version: str = "1.0"
    status: str = "Draft"
    review_date: str = ""
    approved_by: str = ""
    acknowledgement_rate: float = 0.0
    content: str = ""
