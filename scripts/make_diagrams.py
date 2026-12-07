"""Generate diagrams from real seeded data.

Outputs:
- docs/architecture.png — architecture diagram (matplotlib)
- docs/screenshots/framework-implementation.png — implementation % by framework
- docs/screenshots/risk-heatmap.png — risk counts by inherent severity

Run:  python scripts/make_diagrams.py
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from scripts.seed_data import seed
from src.database import connect, fetch_all
from src.frameworks import framework_progress
from src.risk import heatmap_counts

ROOT = os.path.join(os.path.dirname(__file__), "..")
DB = os.path.join(ROOT, "data", "finance-healthcare-grc.db")


def architecture():
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis("off")
    ax.set_title("Finance & Healthcare Compliance GRC — Architecture\n"
                 "Meridian Health & Capital (fictional, synthetic data only)", fontsize=13, weight="bold")

    def box(x, y, w, h, title, lines, color="#dbeafe"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                                    fc=color, ec="#1e40af"))
        ax.text(x + w / 2, y + h - 0.35, title, ha="center", fontsize=11, weight="bold")
        ax.text(x + w / 2, y + h / 2 - 0.3, "\n".join(lines), ha="center", va="center", fontsize=9)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#1e40af", lw=1.5))

    box(4, 5.4, 4, 1.2, "Streamlit UI (app.py)", ["Dashboard", "Frameworks · Risks", "Audits · Vendors", "Policies · Reports"], "#bfdbfe")
    box(0.3, 3.2, 3.4, 1.6, "src/ package", ["frameworks.py", "risk.py · audit.py", "vendor.py · policy.py", "reports.py"], "#dbeafe")
    box(4.3, 3.2, 3.4, 1.6, "SQLite (data/*.db)", ["controls · risks", "audits · findings", "vendors · policies"], "#fef3c7")
    box(8.3, 3.2, 3.4, 1.6, "scripts/seed_data.py", ["70 controls · 20 risks", "3 audits · 14 findings", "7 vendors · 10 policies"], "#dcfce7")
    box(0.3, 0.8, 5.4, 1.6, "Frameworks mapped", ["HIPAA Security Rule (18 stds)", "PCI DSS v4.0 (12 reqs)", "GLBA · FFIEC · SOC 2 · NIST CSF 2.0"], "#f3e8ff")
    box(6.3, 0.8, 5.4, 1.6, "Outputs", ["CSV + Markdown reports", "PDF via reportlab", "pytest (tests/) — 30+ tests"], "#fee2e2")
    arrow(6, 5.4, 6, 4.9)
    arrow(3.7, 4.0, 4.3, 4.0)
    arrow(7.7, 4.0, 8.3, 4.0)
    arrow(6, 3.2, 6, 2.5)
    arrow(3.0, 3.2, 3.0, 2.5)
    arrow(9.0, 3.2, 9.0, 2.5)
    ax.text(6, 0.3, "All data synthetic · fictional companies only · no real PHI / cardholder data / PII",
            ha="center", fontsize=9, style="italic")
    out = os.path.join(ROOT, "docs", "architecture.png")
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)
    return out


def framework_chart(prog):
    fws = sorted(prog)
    pcts = [prog[f][2] for f in fws]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(fws, pcts, color="#2563eb")
    ax.set_ylim(0, 100); ax.set_ylabel("% implemented"); ax.set_title("Control implementation % by framework (real seeded data)")
    for i, p in enumerate(pcts):
        ax.text(i, p + 2, f"{p}%", ha="center")
    out = os.path.join(ROOT, "docs", "screenshots", "framework-implementation.png")
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)
    return out


def risk_chart(mix):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(list(mix.keys()), list(mix.values()),
           color=["#dc2626", "#ea580c", "#ca8a04", "#16a34a"])
    ax.set_ylabel("Risks"); ax.set_title("Risks by inherent severity (real seeded data)")
    for i, v in enumerate(mix.values()):
        ax.text(i, v + 0.3, str(v), ha="center")
    out = os.path.join(ROOT, "docs", "screenshots", "risk-heatmap.png")
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)
    return out


if __name__ == "__main__":
    seed(DB, reset=True)
    conn = connect(DB)
    controls = fetch_all(conn, "controls")
    risks = fetch_all(conn, "risks")
    print("architecture:", architecture())
    print("framework chart:", framework_chart(framework_progress(controls)))
    print("risk chart:", risk_chart(heatmap_counts(risks)))
    conn.close()
