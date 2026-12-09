"""Read-only explanation of the existing correction boundary."""
from app.correction_policy import allowed_decisions


def correction_block(row, message, finding, approval, *, archived, retry_pending, now):
    if approval:
        return "decision_recorded"
    if archived:
        return "archived"
    if row["effective_status"] != "unknown":
        return "not_unknown"
    if not finding or not allowed_decisions(finding):
        return "protected_finding"
    if row["raw_sha256"] is None:
        return "original_unconfirmed"
    if row["effect_key"]:
        return "file_effect_exists"
    if message["owner"]:
        return "processing_active" if message["lease_until"] > now else "owner_unresolved"
    if retry_pending:
        return "retry_pending"
    if message["completed_revision"] != message["revision"]:
        return "mail_completion_pending"
    if message["state"] not in {"waiting_correction", "done", "failed"}:
        return "state_unresolved"
    return None
