"""Finance & Healthcare Compliance GRC Platform — Streamlit app.

Run:  streamlit run app.py
Scenario: "Meridian Health & Capital" (fictional combined health system +
community bank). ALL DATA IS SYNTHETIC. Nothing here is a compliance
attestation, audit opinion, or certification.

No login: this is a lab demonstrator. Authentication and role-based access
live in the companion SecureGRC project; see docs/LIMITATIONS.md.
All figures are computed from data/finance-healthcare-grc.db (seeded by
scripts/seed_data.py). Nothing is hard-coded.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import plotly.express as px
import streamlit as st

from src.audit import finding_counts, open_findings, remediation_rate
from src.database import connect, fetch_all
from src.frameworks import (FFIEC_DOMAINS, FRAMEWORKS, GLBA_ELEMENTS,
                            HIPAA_SAFEGUARDS, NIST_FUNCTIONS, PCI_REQUIREMENTS,
                            SOC2_CATEGORIES, framework_progress, gap_controls,
                            hipaa_standard_refs)
from src.reports import REPORTS, build_report_text, export_pdf, risk_rows, rows_to_csv
from src.risk import heatmap_counts, overall_risk_score, severity_for_score
from src.vendor import baa_status_summary, vendors_by_tier, vendors_missing_baa

st.set_page_config(page_title="Finance & Healthcare Compliance GRC", layout="wide")
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "finance-healthcare-grc.db")
DISCLAIMER = ("SYNTHETIC LAB DATA — fictional organisation 'Meridian Health & Capital'. "
              "Not a compliance attestation, audit opinion, or certification.")


def get_conn():
    if not os.path.exists(DB):
        st.error("Database not found. Run: python scripts/seed_data.py")
        st.stop()
    return connect(DB)


conn = get_conn()
controls = fetch_all(conn, "controls")
risks = fetch_all(conn, "risks")
audits = fetch_all(conn, "audits")
findings = fetch_all(conn, "findings")
vendors = fetch_all(conn, "vendors")
policies = fetch_all(conn, "policies")

st.sidebar.title("Finance & Healthcare GRC")
st.sidebar.caption("Meridian Health & Capital (fictional)")
page = st.sidebar.radio("Navigate", ["Dashboard", "Frameworks", "Risk Register",
                                     "Audits & Findings", "Vendors & BAAs",
                                     "Policies", "Reports"])
st.sidebar.warning(DISCLAIMER)
st.sidebar.info("No login in this lab app. Auth lives in SecureGRC — see LIMITATIONS.md.")

if page == "Dashboard":
    st.title("Finance & Healthcare Compliance GRC")
    st.caption(DISCLAIMER)
    prog = framework_progress(controls)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Controls tracked", len(controls))
    c2.metric("Risks tracked", len(risks))
    c3.metric("Open findings", len(open_findings(conn)))
    c4.metric("Mean inherent risk score", overall_risk_score(risks))
    st.subheader("Framework implementation")
    prog_df = pd.DataFrame(
        [{"Framework": fw, "Implemented": d, "Total": t, "% Implemented": p}
         for fw, (d, t, p) in sorted(prog.items())])
    st.dataframe(prog_df, use_container_width=True)
    fig = px.bar(prog_df, x="Framework", y="% Implemented", color="Framework",
                 title="Implementation % by framework")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Risk severity mix (inherent)")
    mix = heatmap_counts(risks)
    st.plotly_chart(px.bar(x=list(mix.keys()), y=list(mix.values()),
                           labels={"x": "Severity", "y": "Risks"},
                           title="Risks by inherent severity"), use_container_width=True)
    st.subheader("Highest inherent risks")
    top = sorted(risk_rows(risks), key=lambda r: -r["inherent_score"])[:5]
    st.dataframe(pd.DataFrame(top)[["id", "title", "sector", "owner", "likelihood",
                                    "impact", "inherent_score", "severity", "status"]],
                 use_container_width=True)

elif page == "Frameworks":
    st.title("Frameworks")
    st.caption("Versions are labelled on each tab. Mappings are summaries for lab use.")
    tabs = st.tabs(list(FRAMEWORKS))
    for tab, fw in zip(tabs, FRAMEWORKS):
        with tab:
            st.subheader(fw)
            st.caption(FRAMEWORKS[fw]["version"])
            subset = [c for c in controls if c["framework"] == fw]
            done, total, pct = framework_progress(subset).get(fw, (0, len(subset), 0.0))
            st.metric("Implemented", f"{done} / {total} ({pct}%)")
            if fw == "HIPAA":
                st.write(f"Security Rule standards mapped: {len(hipaa_standard_refs())} "
                         "(9 administrative, 4 physical, 5 technical).")
                for group, standards in HIPAA_SAFEGUARDS.items():
                    st.markdown(f"**{group} safeguards**")
                    st.write(", ".join(f"{ref} {name}" for ref, name in standards))
            elif fw == "PCI DSS":
                st.write("PCI DSS v4.0 — 12 requirements:")
                for n, name in PCI_REQUIREMENTS:
                    st.write(f"{n}. {name}")
            elif fw == "GLBA":
                st.write("GLBA Safeguards Rule elements:")
                for ref, name in GLBA_ELEMENTS:
                    st.write(f"{ref} — {name}")
            elif fw == "FFIEC":
                st.write("FFIEC IT Examination Handbook domains:")
                for d in FFIEC_DOMAINS:
                    st.write(f"- {d}")
            elif fw == "SOC 2":
                for cat, desc in SOC2_CATEGORIES.items():
                    st.write(f"**{cat}** — {desc}")
            elif fw == "NIST CSF":
                for code, name in NIST_FUNCTIONS.items():
                    st.write(f"**{code}** — {name}")
            st.dataframe(pd.DataFrame(subset)[["id", "title", "framework_ref",
                                               "implementation_status", "owner", "evidence_ref", "gap"]],
                         use_container_width=True)

elif page == "Risk Register":
    st.title("Risk Register")
    sector = st.selectbox("Sector", ["All", "Healthcare", "Finance", "Shared"])
    rows = risk_rows(risks)
    if sector != "All":
        rows = [r for r in rows if r["sector"] == sector]
    st.dataframe(pd.DataFrame(rows)[["id", "title", "sector", "category", "owner",
                                     "likelihood", "impact", "inherent_score", "severity",
                                     "control_effectiveness", "treatment", "status", "due_date"]],
                 use_container_width=True)
    st.subheader("Risk heatmap (likelihood x impact)")
    heat = pd.DataFrame(rows)
    if not heat.empty:
        pivot = heat.pivot_table(index="impact", columns="likelihood", values="id",
                                 aggfunc="count", fill_value=0).reindex(index=[5, 4, 3, 2, 1])
        st.dataframe(pivot, use_container_width=True)

elif page == "Audits & Findings":
    st.title("Audits & Findings")
    for a in audits:
        st.subheader(a["title"])
        st.caption(f"{a['framework']} — {a['assessment_type']} | {a['status']} | {a['start_date']} to {a['end_date']}")
        st.write(a["scope"])
        counts = finding_counts(conn, a["id"])
        st.write("Findings by status: " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
        st.dataframe(pd.DataFrame([f for f in findings if f["audit_id"] == a["id"]])
                     [["id", "title", "severity", "owner", "status", "due_date", "corrective_action"]],
                     use_container_width=True)
    st.metric("Remediation rate (closed findings)", f"{remediation_rate(conn)}%")

elif page == "Vendors & BAAs":
    st.title("Vendors & Business Associate Agreements")
    st.caption("A BAA is required for any vendor handling PHI (45 CFR 164.502(e)).")
    missing = vendors_missing_baa(vendors)
    if missing:
        st.error(f"{len(missing)} vendor(s) handle PHI without a signed BAA: "
                 + ", ".join(v["name"] for v in missing))
    st.write("BAA status: " + ", ".join(f"{k}: {v}" for k, v in baa_status_summary(vendors).items() if v))
    st.write("Risk tiers: " + ", ".join(f"{k}: {v}" for k, v in vendors_by_tier(vendors).items() if v))
    st.dataframe(pd.DataFrame(vendors)[["id", "name", "service", "data_handled",
                                        "baa_status", "baa_expiry", "risk_tier",
                                        "assessment_status", "approval_status"]],
                 use_container_width=True)

elif page == "Policies":
    st.title("Policies")
    st.dataframe(pd.DataFrame(policies)[["id", "title", "category", "owner", "version",
                                         "status", "review_date", "approved_by",
                                         "acknowledgement_rate"]], use_container_width=True)

elif page == "Reports":
    st.title("Reports")
    st.caption(DISCLAIMER)
    report_id = st.selectbox("Report", list(REPORTS), format_func=lambda k: REPORTS[k])
    text = build_report_text(report_id, conn)
    st.markdown(text)
    csv_cols = {"hipaa_gap": ["id", "title", "framework_ref", "implementation_status", "gap"],
                "pci_readiness": ["id", "title", "framework_ref", "implementation_status", "evidence_ref"]}.get(report_id)
    if csv_cols:
        subset = [c for c in controls if c["framework"] == ("HIPAA" if report_id == "hipaa_gap" else "PCI DSS")]
        st.download_button("Download CSV", rows_to_csv(subset, csv_cols),
                           file_name=f"{report_id}.csv", mime="text/csv")
    if st.button("Download PDF"):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", f"{report_id}.pdf")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        export_pdf(report_id, text, path)
        st.success(f"PDF written to {path}")
