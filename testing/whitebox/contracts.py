"""CrossHair contracts for the CRM rules in backend/app/rules.py."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "backend"))

from app.rules import (  # noqa: E402
    amount_allowed,
    clean_body,
    clean_email,
    clean_name,
    clean_stage,
    clean_status,
    deal_outcome,
)


def _err(func, value) -> str:
    try:
        func(value)
        return ""
    except ValueError as exc:
        return str(exc)


def blank_name_is_rejected() -> bool:
    """post: _ == True"""
    return _err(clean_name, "   ") == "Name is required"


def name_of_length_120_is_kept() -> bool:
    """post: _ == True"""
    return clean_name("N" * 120) == "N" * 120


def name_of_length_121_is_rejected() -> bool:
    """post: _ == True"""
    return _err(clean_name, "N" * 121) == "Name is too long"


def empty_email_is_allowed() -> bool:
    """post: _ == True"""
    return clean_email("  ") == ""


def dotted_email_is_allowed() -> bool:
    """post: _ == True"""
    return clean_email("nila@field.example") == "nila@field.example"


def email_without_at_is_rejected() -> bool:
    """post: _ == True"""
    return "name@domain" in _err(clean_email, "nope")


def email_without_dot_is_rejected() -> bool:
    """post: _ == True"""
    return "name@domain" in _err(clean_email, "nila@field")


def lead_status_is_known() -> bool:
    """post: _ == True"""
    return clean_status("lead") == "lead"


def vip_status_is_rejected() -> bool:
    """post: _ == True"""
    return "lead, active, or inactive" in _err(clean_status, "vip")


def amount_around_zero(value: int) -> bool:
    """pre: -1 <= value <= 1
    post: _ == (value >= 0)
    """
    return amount_allowed(value)


def won_stage_is_known() -> bool:
    """post: _ == True"""
    return clean_stage("won") == "won"


def archived_stage_is_rejected() -> bool:
    """post: _ == True"""
    return "won, or lost" in _err(clean_stage, "archived")


def note_of_length_500_is_kept() -> bool:
    """post: _ == True"""
    return clean_body("x" * 500) == "x" * 500


def note_of_length_501_is_rejected() -> bool:
    """post: _ == True"""
    return _err(clean_body, "x" * 501) == "Note is too long"


def deal_decision(exists: bool, title_ok: bool, amount_ok: bool, stage_ok: bool) -> str:
    """post: _ == ("201" if title_ok and amount_ok and stage_ok and exists else "404" if title_ok and amount_ok and stage_ok else "422")
    """
    return deal_outcome(exists, title_ok, amount_ok, stage_ok)
