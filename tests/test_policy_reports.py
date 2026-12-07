"""Tests for policies and report generation (CSV, Markdown, PDF)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest

from scripts.seed_data import seed
from src.database import connect, fetch_all
from src.policy import (add_policy, average_acknowledgement,
                        policies_due_for_review, policy_counts_by_category)
from src.reports import REPORTS, build_report_text, export_pdf, risk_rows, rows_to_csv


@pytest.fixture()
def conn(tmp_path):
    path = str(tmp_path / "test.db")
    seed(path, reset=True)
    c = connect(path)
    yield c
    c.close()


def test_policy_counts(conn):
    policies = fetch_all(conn, "policies")
    assert len(policies) == 10
    assert sum(1 for p in policies if p["status"] == "Approved") == 9


def test_policies_due_for_review(conn):
    # POL-09 is Under Review (not counted); none approved are past review date yet.
    assert policies_due_for_review(fetch_all(conn, "policies"), "2026-12-07") == []
    due = policies_due_for_review(fetch_all(conn, "policies"), "2027-07-01")
    assert len(due) == 9  # all approved policies' review dates fall before 2027-07-01


def test_average_acknowledgement(conn):
    assert average_acknowledgement(fetch_all(conn, "policies")) == 90.2


def test_policy_counts_by_category(conn):
    counts = policy_counts_by_category(fetch_all(conn, "policies"))
    assert counts["HIPAA"] == 3
    assert counts["General"] == 6
    assert counts["PCI DSS"] == 1


def test_add_policy_rejects_bad_status(conn):
    with pytest.raises(ValueError):
        add_policy(conn, {"id": "POL-99", "title": "Bad", "status": "Published"})


def test_all_five_reports_defined():
    assert set(REPORTS) == {"hipaa_gap", "pci_readiness", "glba_ffiec", "executive", "remediation"}


def test_all_reports_build(conn):
    for report_id in REPORTS:
        text = build_report_text(report_id, conn)
        assert REPORTS[report_id] in text
        assert "SYNTHETIC LAB REPORT" in text
        assert "Not a compliance attestation" in text


def test_hipaa_gap_report_contents(conn):
    text = build_report_text("hipaa_gap", conn)
    assert "19 of 30" in text
    assert "H-23" in text  # unencrypted legacy archive gap


def test_pci_readiness_report_labels_not_qsa(conn):
    text = build_report_text("pci_readiness", conn)
    assert "NOT an assessment by a Qualified Security Assessor" in text
    assert "8 of 12" in text


def test_executive_report_contents(conn):
    text = build_report_text("executive", conn)
    assert "20 risks" in text
    assert "11 open findings" in text


def test_remediation_report_contents(conn):
    text = build_report_text("remediation", conn)
    assert "FND-01" in text
    assert "FND-06" not in text  # closed findings are not listed as open


def test_unknown_report_rejected(conn):
    with pytest.raises(ValueError):
        build_report_text("nope", conn)


def test_rows_to_csv_roundtrip(conn):
    risks = risk_rows(fetch_all(conn, "risks"))
    csv_text = rows_to_csv(risks, ["id", "title", "inherent_score", "severity"])
    lines = csv_text.strip().splitlines()
    assert lines[0] == "id,title,inherent_score,severity"
    assert len(lines) == 21  # header + 20 risks
    assert lines[1].startswith("R-01,")
    assert "Critical" in csv_text


def test_export_pdf_creates_file(conn, tmp_path):
    text = build_report_text("executive", conn)
    path = str(tmp_path / "executive.pdf")
    out = export_pdf("executive", text, path)
    assert out == path
    assert os.path.exists(path)
    assert os.path.getsize(path) > 1000
    with open(path, "rb") as fh:
        assert fh.read(4) == b"%PDF"


def test_risk_rows_add_scores(conn):
    rows = risk_rows(fetch_all(conn, "risks"))
    r01 = [r for r in rows if r["id"] == "R-01"][0]
    assert r01["inherent_score"] == 20
    assert r01["severity"] == "Critical"
