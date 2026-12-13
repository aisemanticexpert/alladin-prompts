"""Offline demonstration of output validation. Python 3.11+, no dependencies."""
from __future__ import annotations
from decimal import Decimal, InvalidOperation

KEYS = {"number", "total", "currency", "evidence", "review"}

def validate_invoice(raw: dict, source: str) -> dict:
    if set(raw) != KEYS:
        raise ValueError(f"Expected keys {sorted(KEYS)}")
    if not isinstance(raw["review"], bool):
        raise ValueError("review must be boolean")
    if not isinstance(raw["evidence"], dict):
        raise ValueError("evidence must be a map")
    for field in ("number", "total", "currency"):
        value = raw[field]
        if value is not None and not isinstance(value, str):
            raise ValueError(f"{field} must be string or null")
        span = raw["evidence"].get(field)
        if value is not None and (not isinstance(span, str) or span not in source):
            raise ValueError(f"{field} has no literal source span")
    if raw["currency"] not in (None, "USD", "EUR", "GBP"):
        raise ValueError("unsupported currency in this illustrative workflow")
    if raw["total"] is not None:
        try:
            amount = Decimal(raw["total"])
        except InvalidOperation as exc:
            raise ValueError("total is not a decimal") from exc
        if not amount.is_finite() or amount < 0:
            raise ValueError("total is not a finite nonnegative amount")
    return raw

def validate_policy_answer(raw: dict, allowed_ids: set[str]) -> dict:
    if set(raw) != {"reply", "evidence", "status", "missing_inputs"}:
        raise ValueError("wrong policy-answer fields")
    if raw["status"] not in {"answerable", "needs_information", "needs_review"}:
        raise ValueError("unknown status")
    if not isinstance(raw["reply"], str) or not isinstance(raw["evidence"], list):
        raise ValueError("wrong field type")
    if not set(raw["evidence"]).issubset(allowed_ids):
        raise ValueError("citation was not in authorized packet")
    if not isinstance(raw["missing_inputs"], list):
        raise ValueError("missing_inputs must be a list")
    return raw

