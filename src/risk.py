"""Sector risk scoring: 1-5 likelihood x 1-5 impact, inherent vs residual.

Inherent score = likelihood x impact (1-25). Residual score reduces the
inherent score by control effectiveness (0.0 = no controls, 1.0 = fully
effective) and rounds to the nearest integer, floored at 1.
"""
from __future__ import annotations

MIN_SCORE, MAX_SCORE = 1, 25


def validate_rating(value: int, name: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer 1-5, got {value!r}")
    if not 1 <= value <= 5:
        raise ValueError(f"{name} must be 1-5, got {value}")
    return value


def inherent_score(likelihood: int, impact: int) -> int:
    validate_rating(likelihood, "likelihood")
    validate_rating(impact, "impact")
    return likelihood * impact


def residual_score(likelihood: int, impact: int, control_effectiveness: float) -> int:
    """Residual = round(inherent * (1 - effectiveness)), minimum 1."""
    if not 0.0 <= control_effectiveness <= 1.0:
        raise ValueError(f"control_effectiveness must be 0.0-1.0, got {control_effectiveness}")
    inherent = inherent_score(likelihood, impact)
    return max(1, round(inherent * (1.0 - control_effectiveness)))


def severity_for_score(score: int) -> str:
    if score >= 20:
        return "Critical"
    if score >= 12:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def risk_level(likelihood: int, impact: int) -> str:
    return severity_for_score(inherent_score(likelihood, impact))


def heatmap_counts(risks):
    """Count risks by inherent severity band."""
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for r in risks:
        counts[severity_for_score(r["likelihood"] * r["impact"])] += 1
    return counts


def overall_risk_score(risks) -> float:
    """Mean inherent score across risks (0.0 when there are none)."""
    if not risks:
        return 0.0
    return round(sum(r["likelihood"] * r["impact"] for r in risks) / len(risks), 2)


def overdue_risks(risks, today: str):
    """Open risks whose due date has passed."""
    return [r for r in risks
            if r["status"] in ("Open", "Mitigating") and r.get("due_date") and r["due_date"] < today]
