"""Report generation: CSV, Markdown text, and PDF (reportlab).

Reports are computed from the live SQLite database — nothing is hard-coded.
Every report is labelled as a synthetic-lab report for the fictional
"Meridian Health & Capital" scenario; none of them is a compliance
attestation, audit opinion, or certification.
"""
from __future__ import annotations

import csv
import io
import os

from src.frameworks import framework_progress, gap_controls
from src.risk import heatmap_counts, overall_risk_score, severity_for_score

DISCLAIMER = ("SYNTHETIC LAB REPORT — fictional organisation 'Meridian Health & Capital'. "
              "Not a compliance attestation, audit opinion, or certification. "
              "All data is synthetic; no real PHI, cardholder data, or PII.")

REPORTS = {
    "hipaa_gap": "HIPAA Security Rule Gap Report",
    "pci_readiness": "PCI DSS v4.0 Readiness Report (NOT a QSA assessment)",
    "glba_ffiec": "GLBA / FFIEC Summary Report",
    "executive": "Executive Summary",
    "remediation": "Remediation Status Report",
}


def rows_to_csv(rows, columns) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=columns, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in columns})
    return buf.getvalue()


def _section(title, body):
    return f"\n## {title}\n\n{body}\n"


def build_report_text(report_id: str, conn) -> str:
    if report_id not in REPORTS:
        raise ValueError(f"unknown report {report_id}")
    from src.database import fetch_all
    controls = fetch_all(conn, "controls")
    risks = fetch_all(conn, "risks")
    findings = fetch_all(conn, "findings")
    vendors = fetch_all(conn, "vendors")
    policies = fetch_all(conn, "policies")
    lines = [f"# {REPORTS[report_id]}", "", DISCLAIMER, ""]

    if report_id == "hipaa_gap":
        hipaa = [c for c in controls if c["framework"] == "HIPAA"]
        gaps = gap_controls(hipaa)
        done, total, pct = framework_progress(hipaa).get("HIPAA", (0, len(hipaa), 0.0))
        lines.append(_section("Coverage", f"{done} of {total} HIPAA controls fully implemented ({pct}%)."))
        lines.append(_section("Open Gaps", "\n".join(
            f"- {c['id']} {c['title']} ({c['framework_ref']}) — {c['implementation_status']}: {c['gap']}"
            for c in gaps) or "No open gaps."))
    elif report_id == "pci_readiness":
        pci = [c for c in controls if c["framework"] == "PCI DSS"]
        done, total, pct = framework_progress(pci).get("PCI DSS", (0, len(pci), 0.0))
        lines.append(_section("Readiness",
                              f"{done} of {total} PCI DSS v4.0 requirements mapped and fully implemented ({pct}%). "
                              "This is an internal readiness review, NOT an assessment by a Qualified Security Assessor (QSA)."))
        lines.append(_section("Requirements",
                              "\n".join(f"- Req {c['framework_ref']}: {c['title']} — {c['implementation_status']}"
                                        for c in pci)))
    elif report_id == "glba_ffiec":
        for fw in ("GLBA", "FFIEC"):
            subset = [c for c in controls if c["framework"] == fw]
            done, total, pct = framework_progress(subset).get(fw, (0, len(subset), 0.0))
            lines.append(_section(fw, f"{done} of {total} controls fully implemented ({pct}%)."))
    elif report_id == "executive":
        prog = framework_progress(controls)
        lines.append(_section("Framework Coverage", "\n".join(
            f"- {fw}: {d}/{t} implemented ({p}%)" for fw, (d, t, p) in sorted(prog.items()))))
        lines.append(_section("Risk Posture",
                              f"{len(risks)} risks tracked; mean inherent score {overall_risk_score(risks)}; "
                              f"severity mix {heatmap_counts(risks)}."))
        open_f = [f for f in findings if f["status"] in ("Open", "In Progress", "Overdue")]
        lines.append(_section("Findings", f"{len(open_f)} open findings of {len(findings)} total."))
        lines.append(_section("Vendors", f"{len(vendors)} vendors tracked; "
                              f"{sum(1 for v in vendors if v['baa_status'] == 'Signed')} signed BAAs."))
        lines.append(_section("Policies", f"{len(policies)} policies; "
                              f"{sum(1 for p in policies if p['status'] == 'Approved')} approved."))
    elif report_id == "remediation":
        by_status = {}
        for f in findings:
            by_status[f["status"]] = by_status.get(f["status"], 0) + 1
        lines.append(_section("Findings by Status", "\n".join(f"- {k}: {v}" for k, v in sorted(by_status.items()))))
        lines.append(_section("Open Findings", "\n".join(
            f"- {f['id']} [{f['severity']}] {f['title']} — owner {f['owner']}, due {f['due_date']}: {f['corrective_action']}"
            for f in findings if f["status"] in ("Open", "In Progress", "Overdue")) or "None open."))
    else:
        raise ValueError(f"unknown report {report_id}")
    return "\n".join(lines)


def export_pdf(report_id: str, text: str, path: str) -> str:
    """Write the report as a PDF with reportlab. Returns the path written."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path, pagesize=A4, title=REPORTS[report_id])
    story = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            story.append(Spacer(1, 6))
        elif line.startswith("# "):
            story.append(Paragraph(line[2:], styles["Title"]))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], styles["Heading2"]))
        elif line.startswith("- "):
            story.append(Paragraph("• " + line[2:], styles["BodyText"]))
        else:
            story.append(Paragraph(line, styles["BodyText"]))
    doc.build(story)
    return path


def risk_rows(risks):
    return [{**r, "inherent_score": r["likelihood"] * r["impact"],
             "severity": severity_for_score(r["likelihood"] * r["impact"])} for r in risks]
