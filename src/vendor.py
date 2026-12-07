"""Vendor / third-party risk, including HIPAA Business Associate Agreement (BAA) tracking.

A vendor that creates, receives, maintains, or transmits PHI on behalf of a
covered entity is a Business Associate and must have a signed BAA (45 CFR
164.502(e), 164.504(e)). Finance third-party risk follows FFIEC outsourcing
guidance: vendors are tiered by criticality and assessed before approval.
"""
from __future__ import annotations

from src.models import BAA_STATUSES

# BAA is required whenever the vendor handles PHI.
BAA_REQUIRED_DATA = ("PHI",)


def baa_required(data_handled: str) -> bool:
    return data_handled.strip().upper() == "PHI"


def baa_compliant(vendor: dict) -> bool:
    """True when no BAA is required, or a signed (non-expired) BAA is on file."""
    if not baa_required(vendor.get("data_handled", "")):
        return True
    return vendor.get("baa_status") == "Signed"


def vendors_missing_baa(vendors):
    """Vendors handling PHI without a signed BAA."""
    return [v for v in vendors if baa_required(v.get("data_handled", "")) and v.get("baa_status") != "Signed"]


def baas_expiring_soon(vendors, today: str, within_days: int = 90) -> list:
    """Signed BAAs expiring within `within_days` of `today` (YYYY-MM-DD)."""
    from datetime import datetime, timedelta
    cutoff = (datetime.strptime(today, "%Y-%m-%d") + timedelta(days=within_days)).strftime("%Y-%m-%d")
    return [v for v in vendors
            if v.get("baa_status") == "Signed" and v.get("baa_expiry")
            and today <= v["baa_expiry"] <= cutoff]


def baa_status_summary(vendors):
    counts = {s: 0 for s in BAA_STATUSES}
    for v in vendors:
        counts[v.get("baa_status", "Not Required")] = counts.get(v.get("baa_status", "Not Required"), 0) + 1
    return counts


def add_vendor(conn, vendor: dict) -> str:
    if vendor.get("baa_status") not in BAA_STATUSES:
        raise ValueError(f"baa_status must be one of {BAA_STATUSES}")
    if baa_required(vendor.get("data_handled", "")) and vendor.get("baa_status") == "Not Required":
        raise ValueError("vendor handles PHI: BAA status cannot be 'Not Required'")
    conn.execute(
        "INSERT INTO vendors (id,name,service,data_handled,baa_status,baa_expiry,"
        "risk_tier,assessment_status,approval_status) VALUES (?,?,?,?,?,?,?,?,?)",
        (vendor["id"], vendor["name"], vendor.get("service", ""),
         vendor.get("data_handled", ""), vendor.get("baa_status", "Not Required"),
         vendor.get("baa_expiry", ""), vendor.get("risk_tier", "Medium"),
         vendor.get("assessment_status", "Not Started"),
         vendor.get("approval_status", "Pending")))
    conn.commit()
    return vendor["id"]


def vendors_by_tier(vendors):
    tiers = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for v in vendors:
        tiers[v.get("risk_tier", "Medium")] = tiers.get(v.get("risk_tier", "Medium"), 0) + 1
    return tiers


def unapproved_critical_vendors(vendors):
    return [v for v in vendors
            if v.get("risk_tier") == "Critical" and v.get("approval_status") != "Approved"]
