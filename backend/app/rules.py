"""Validation rules used by the CRM API.

The HTTP handlers call these functions. The white-box contracts call them too.
"""

STATUSES = ("lead", "active", "inactive")
STAGES = ("new", "qualified", "proposal", "won", "lost")
ACTIVITY_KINDS = ("call", "email", "meeting", "note")


def clean_name(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Name is required")
    if len(cleaned) > 120:
        raise ValueError("Name is too long")
    return cleaned


def clean_email(value: str) -> str:
    cleaned = value.strip()
    if cleaned and ("@" not in cleaned or "." not in cleaned.split("@")[-1]):
        raise ValueError("Email must look like a name@domain")
    return cleaned


def clean_status(value: str) -> str:
    if value not in STATUSES:
        raise ValueError("Status must be lead, active, or inactive")
    return value


def clean_title(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Title is required")
    if len(cleaned) > 160:
        raise ValueError("Title is too long")
    return cleaned


def amount_allowed(value: float) -> bool:
    return value >= 0


def clean_stage(value: str) -> str:
    if value not in STAGES:
        raise ValueError("Stage must be new, qualified, proposal, won, or lost")
    return value


def clean_kind(value: str) -> str:
    if value not in ACTIVITY_KINDS:
        raise ValueError("Kind must be call, email, meeting, or note")
    return value


def clean_body(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Activity needs a note")
    if len(cleaned) > 500:
        raise ValueError("Note is too long")
    return cleaned


def deal_outcome(exists: bool, title_ok: bool, amount_ok: bool, stage_ok: bool) -> str:
    """Same order as the API: the body is checked before the customer lookup."""
    if not title_ok or not amount_ok or not stage_ok:
        return "422"
    if not exists:
        return "404"
    return "201"
