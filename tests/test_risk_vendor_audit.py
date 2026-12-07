"""Tests for risk scoring boundaries, BAA tracking, and audit findings."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest

from scripts.seed_data import seed
from src.audit import (add_finding, close_finding, finding_counts,
                       overdue_findings, remediation_rate)
from src.database import connect, fetch_all
from src.risk import (heatmap_counts, inherent_score, overall_risk_score,
                      residual_score, risk_level, severity_for_score)
from src.vendor import (add_vendor, baa_compliant, baa_required,
                        baa_status_summary, baas_expiring_soon,
                        unapproved_critical_vendors, vendors_by_tier,
                        vendors_missing_baa)


@pytest.fixture()
def conn(tmp_path):
    path = str(tmp_path / "test.db")
    seed(path, reset=True)
    c = connect(path)
    yield c
    c.close()


def test_inherent_score_boundaries():
    assert inherent_score(1, 1) == 1
    assert inherent_score(5, 5) == 25
    assert inherent_score(3, 4) == 12


def test_inherent_score_rejects_out_of_range():
    with pytest.raises(ValueError):
        inherent_score(0, 3)
    with pytest.raises(ValueError):
        inherent_score(6, 3)
    with pytest.raises(ValueError):
        inherent_score(3, 0)


def test_severity_bands():
    assert severity_for_score(25) == "Critical"
    assert severity_for_score(20) == "Critical"
    assert severity_for_score(19) == "High"
    assert severity_for_score(12) == "High"
    assert severity_for_score(11) == "Medium"
    assert severity_for_score(5) == "Medium"
    assert severity_for_score(4) == "Low"
    assert severity_for_score(1) == "Low"


def test_residual_score_reduces_with_controls():
    assert residual_score(5, 5, 0.0) == 25
    assert residual_score(5, 5, 1.0) == 1  # floored at 1, never 0
    assert residual_score(4, 5, 0.5) == 10
    assert residual_score(5, 4, 0.45) == 11


def test_residual_score_rejects_bad_effectiveness():
    with pytest.raises(ValueError):
        residual_score(3, 3, 1.5)
    with pytest.raises(ValueError):
        residual_score(3, 3, -0.1)


def test_risk_level_labels():
    assert risk_level(5, 5) == "Critical"
    assert risk_level(1, 1) == "Low"


def test_seeded_risk_mix(conn):
    risks = fetch_all(conn, "risks")
    assert len(risks) == 20
    assert heatmap_counts(risks) == {"Critical": 4, "High": 12, "Medium": 4, "Low": 0}
    assert overall_risk_score(risks) == 14.05


def test_seeded_risks_have_owners_and_treatments(conn):
    for r in fetch_all(conn, "risks"):
        assert r["owner"]
        assert r["treatment"] in ("Mitigate", "Transfer", "Avoid", "Accept")
        assert 1 <= r["likelihood"] <= 5 and 1 <= r["impact"] <= 5


def test_baa_required_only_for_phi():
    assert baa_required("PHI") is True
    assert baa_required("Cardholder Data") is False
    assert baa_required("NPI") is False


def test_baa_compliant_logic():
    assert baa_compliant({"data_handled": "PHI", "baa_status": "Signed"}) is True
    assert baa_compliant({"data_handled": "PHI", "baa_status": "Pending Signature"}) is False
    assert baa_compliant({"data_handled": "Cardholder Data", "baa_status": "Not Required"}) is True


def test_seeded_missing_baa(conn):
    missing = vendors_missing_baa(fetch_all(conn, "vendors"))
    assert [v["id"] for v in missing] == ["V-04"]  # Summit Medical Billing


def test_baa_expiring_soon(conn):
    soon = baas_expiring_soon(fetch_all(conn, "vendors"), "2026-12-07")
    assert [v["id"] for v in soon] == ["V-06"]  # ClearPath, expires 2026-12-31
    assert baas_expiring_soon(fetch_all(conn, "vendors"), "2026-12-07", within_days=7) == []


def test_baa_status_summary(conn):
    summary = baa_status_summary(fetch_all(conn, "vendors"))
    assert summary["Signed"] == 4
    assert summary["Pending Signature"] == 1
    assert summary["Not Required"] == 2


def test_vendors_by_tier(conn):
    assert vendors_by_tier(fetch_all(conn, "vendors")) == {"Critical": 3, "High": 3, "Medium": 1, "Low": 0}


def test_unapproved_critical_vendors_none(conn):
    assert unapproved_critical_vendors(fetch_all(conn, "vendors")) == []


def test_add_vendor_rejects_phi_without_baa(conn):
    with pytest.raises(ValueError):
        add_vendor(conn, {"id": "V-99", "name": "Test", "data_handled": "PHI",
                          "baa_status": "Not Required"})


def test_add_vendor_rejects_bad_baa_status(conn):
    with pytest.raises(ValueError):
        add_vendor(conn, {"id": "V-99", "name": "Test", "data_handled": "NPI",
                          "baa_status": "Maybe"})


def test_audit_finding_creation(conn):
    fid = add_finding(conn, {"id": "FND-99", "audit_id": "A-01", "title": "Test finding",
                             "severity": "High", "owner": "CISO", "status": "Open",
                             "due_date": "2027-02-01", "corrective_action": "Fix it."})
    assert fid == "FND-99"
    assert finding_counts(conn, "A-01")["Open"] == 4  # 3 seeded + the new one


def test_audit_finding_rejects_bad_severity(conn):
    with pytest.raises(ValueError):
        add_finding(conn, {"id": "FND-98", "audit_id": "A-01", "title": "Bad",
                           "severity": "Extreme"})


def test_close_finding(conn):
    close_finding(conn, "FND-01", "2026-12-07")
    rows = [f for f in fetch_all(conn, "findings") if f["id"] == "FND-01"]
    assert rows[0]["status"] == "Closed"
    assert rows[0]["completed_date"] == "2026-12-07"


def test_close_finding_unknown_id(conn):
    with pytest.raises(KeyError):
        close_finding(conn, "FND-404", "2026-12-07")


def test_seeded_finding_counts(conn):
    assert finding_counts(conn, "A-01") == {"Closed": 1, "In Progress": 2, "Open": 3}
    assert finding_counts(conn, "A-02") == {"Closed": 1, "In Progress": 1, "Open": 3}
    assert finding_counts(conn, "A-03") == {"Closed": 1, "Open": 2}


def test_remediation_rate(conn):
    assert remediation_rate(conn) == 21.4  # 3 of 14 closed


def test_overdue_findings(conn):
    # As of 2027-02-01, findings due before then and still open count as overdue.
    overdue = overdue_findings(conn, "2027-02-01")
    ids = {f["id"] for f in overdue}
    assert "FND-01" in ids and "FND-03" in ids  # due 2027-01-31 / 2027-01-15
    assert "FND-06" not in ids  # closed
    assert "FND-10" not in ids  # due 2027-03-31
