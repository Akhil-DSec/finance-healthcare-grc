"""Audit and finding management, including remediation tracking."""
from __future__ import annotations

from src.models import FINDING_STATUSES, SEVERITIES


def create_audit(conn, audit: dict) -> str:
    conn.execute(
        "INSERT INTO audits (id,title,framework,scope,auditor,start_date,end_date,"
        "status,assessment_type,notes) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (audit["id"], audit["title"], audit.get("framework", ""), audit.get("scope", ""),
         audit.get("auditor", ""), audit.get("start_date", ""), audit.get("end_date", ""),
         audit.get("status", "Planned"), audit.get("assessment_type", ""),
         audit.get("notes", "")))
    conn.commit()
    return audit["id"]


def add_finding(conn, finding: dict) -> str:
    if finding.get("severity") not in SEVERITIES:
        raise ValueError(f"severity must be one of {SEVERITIES}, got {finding.get('severity')!r}")
    if finding.get("status", "Open") not in FINDING_STATUSES:
        raise ValueError(f"status must be one of {FINDING_STATUSES}")
    conn.execute(
        "INSERT INTO findings (id,audit_id,title,description,severity,owner,status,"
        "due_date,corrective_action,completed_date) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (finding["id"], finding["audit_id"], finding["title"], finding.get("description", ""),
         finding["severity"], finding.get("owner", ""), finding.get("status", "Open"),
         finding.get("due_date", ""), finding.get("corrective_action", ""),
         finding.get("completed_date", "")))
    conn.commit()
    return finding["id"]


def close_finding(conn, finding_id: str, completed_date: str) -> None:
    cur = conn.execute("UPDATE findings SET status='Closed', completed_date=? WHERE id=?",
                       (completed_date, finding_id))
    if cur.rowcount == 0:
        raise KeyError(f"no finding with id {finding_id}")
    conn.commit()


def findings_for_audit(conn, audit_id: str):
    return [dict(r) for r in conn.execute(
        "SELECT * FROM findings WHERE audit_id=? ORDER BY id", (audit_id,))]


def finding_counts(conn, audit_id: str | None = None):
    where, params = ("", ()) if audit_id is None else ("WHERE audit_id=?", (audit_id,))
    rows = conn.execute(
        f"SELECT status, COUNT(*) c FROM findings {where} GROUP BY status", params)
    return {r["status"]: r["c"] for r in rows}


def open_findings(conn):
    return [dict(r) for r in conn.execute(
        "SELECT * FROM findings WHERE status IN ('Open','In Progress','Overdue') ORDER BY due_date")]


def overdue_findings(conn, today: str):
    return [dict(r) for r in conn.execute(
        "SELECT * FROM findings WHERE status IN ('Open','In Progress','Overdue') "
        "AND due_date != '' AND due_date < ? ORDER BY due_date", (today,))]


def remediation_rate(conn) -> float:
    total = conn.execute("SELECT COUNT(*) FROM findings").fetchone()[0]
    if total == 0:
        return 0.0
    closed = conn.execute("SELECT COUNT(*) FROM findings WHERE status='Closed'").fetchone()[0]
    return round(100.0 * closed / total, 1)
