"""Explicit web decisions only; classification and export eligibility stay unchanged."""
from app.processing_plan import correction_allowed


def allowed_decisions(finding):
    if correction_allowed(finding):
        return ("PDF", "Zahlungsavis", "Mahnung", "ignored", "duplicate")
    # These retained unknown hybrid metadata conflicts may only be closed without export.
    # Failed parsers, unsafe documents and other unknown reasons remain protected.
    if (finding.get("status") == "unknown" and finding.get("method") == "structure"
            and finding.get("format") in {None, "ZUGFeRD/Factur-X"}
            and finding.get("reason") in {"hybrid_profile_mismatch", "unsupported_hybrid_version"}):
        return ("ignored", "duplicate")
    return ()
