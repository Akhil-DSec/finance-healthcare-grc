"""Tests for framework integrity and seeded data."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest

from scripts.seed_data import (FFIEC_CONTROLS, GLBA_CONTROLS, HIPAA_CONTROLS,
                               NIST_CONTROLS, PCI_CONTROLS, SOC2_CONTROLS, seed)
from src.database import connect, fetch_all
from src.frameworks import (FFIEC_DOMAINS, GLBA_ELEMENTS, HIPAA_SAFEGUARD_COUNT,
                            HIPAA_SAFEGUARDS, NIST_FUNCTIONS, PCI_REQUIREMENTS,
                            SOC2_CATEGORIES, framework_progress, gap_controls,
                            hipaa_standard_refs)


@pytest.fixture()
def db(tmp_path):
    path = str(tmp_path / "test.db")
    seed(path, reset=True)
    return path


@pytest.fixture()
def controls(db):
    conn = connect(db)
    rows = fetch_all(conn, "controls")
    conn.close()
    return rows


def test_hipaa_has_18_standards():
    assert HIPAA_SAFEGUARD_COUNT == 18
    assert len(hipaa_standard_refs()) == 18
    assert len(HIPAA_SAFEGUARDS["Administrative"]) == 9
    assert len(HIPAA_SAFEGUARDS["Physical"]) == 4
    assert len(HIPAA_SAFEGUARDS["Technical"]) == 5


def test_hipaa_standard_refs_are_cfr_sections():
    refs = hipaa_standard_refs()
    assert "164.308(a)(1)" in refs
    assert "164.310(d)(1)" in refs
    assert "164.312(e)(1)" in refs
    assert len(set(refs)) == 18  # no duplicates


def test_hipaa_seed_has_30_controls(controls):
    hipaa = [c for c in controls if c["framework"] == "HIPAA"]
    assert len(hipaa) == 30


def test_hipaa_controls_map_to_real_standards(controls):
    refs = set(hipaa_standard_refs())
    for c in [c for c in controls if c["framework"] == "HIPAA"]:
        assert c["framework_ref"] in refs, c


def test_pci_has_12_requirements():
    assert len(PCI_REQUIREMENTS) == 12
    assert [n for n, _ in PCI_REQUIREMENTS] == list(range(1, 13))
    names = dict(PCI_REQUIREMENTS)
    assert names[1] == "Install and Maintain Network Security Controls"
    assert names[3] == "Protect Stored Account Data"
    assert names[10] == "Log and Monitor All Access to System Components and Cardholder Data"
    assert names[12] == "Support Information Security with Organizational Policies and Programs"


def test_pci_seed_has_12_controls(controls):
    pci = [c for c in controls if c["framework"] == "PCI DSS"]
    assert len(pci) == 12
    assert sorted(c["framework_ref"] for c in pci) == sorted(f"Req {n}" for n in range(1, 13))


def test_glba_has_9_elements():
    assert len(GLBA_ELEMENTS) == 9
    assert len(GLBA_CONTROLS) == 9


def test_ffiec_has_8_domains():
    assert len(FFIEC_DOMAINS) == 8
    assert len(FFIEC_CONTROLS) == 8


def test_soc2_has_5_categories():
    assert set(SOC2_CATEGORIES) == {"Security", "Availability", "Processing Integrity",
                                    "Confidentiality", "Privacy"}
    assert len(SOC2_CONTROLS) == 5


def test_nist_csf_2_has_6_functions():
    assert set(NIST_FUNCTIONS) == {"GV", "ID", "PR", "DE", "RS", "RC"}
    assert NIST_FUNCTIONS["GV"] == "Govern"
    assert len(NIST_CONTROLS) == 6


def test_total_controls_is_70(controls):
    assert len(controls) == 70


def test_framework_progress_counts(controls):
    prog = framework_progress(controls)
    assert prog["HIPAA"] == (19, 30, 63.3)
    assert prog["PCI DSS"] == (8, 12, 66.7)
    assert prog["GLBA"] == (5, 9, 55.6)


def test_gap_controls_only_partial_or_not_implemented(controls):
    gaps = gap_controls(controls)
    assert gaps
    assert all(c["implementation_status"] in ("Partially Implemented", "Not Implemented") for c in gaps)
    assert all(c["gap"] for c in gaps)  # every gap explains itself


def test_hipaa_gap_count(controls):
    hipaa = [c for c in controls if c["framework"] == "HIPAA"]
    assert len(gap_controls(hipaa)) == 11
