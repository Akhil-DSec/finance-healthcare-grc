"""Policy lifecycle: review dates, acknowledgement, and status."""
from __future__ import annotations

from src.models import POLICY_STATUSES


def add_policy(conn, policy: dict) -> str:
    if policy.get("status") not in POLICY_STATUSES:
        raise ValueError(f"status must be one of {POLICY_STATUSES}")
    conn.execute(
        "INSERT INTO policies (id,title,category,owner,version,status,review_date,"
        "approved_by,acknowledgement_rate,content) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (policy["id"], policy["title"], policy.get("category", ""), policy.get("owner", ""),
         policy.get("version", "1.0"), policy.get("status", "Draft"),
         policy.get("review_date", ""), policy.get("approved_by", ""),
         policy.get("acknowledgement_rate", 0.0), policy.get("content", "")))
    conn.commit()
    return policy["id"]


def policies_due_for_review(policies, today: str):
    """Approved policies whose review date has passed."""
    return [p for p in policies
            if p.get("status") == "Approved" and p.get("review_date") and p["review_date"] < today]


def average_acknowledgement(policies) -> float:
    approved = [p for p in policies if p.get("status") == "Approved"]
    if not approved:
        return 0.0
    return round(sum(p.get("acknowledgement_rate", 0.0) for p in approved) / len(approved), 1)


def policy_counts_by_category(policies):
    counts = {}
    for p in policies:
        counts[p.get("category", "Uncategorised")] = counts.get(p.get("category", "Uncategorised"), 0) + 1
    return counts
