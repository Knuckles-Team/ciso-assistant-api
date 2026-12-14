"""The control key a compliance assessment record carries for the control evidence link.

The ``control-evidence-link`` contract keys a control as
``<framework>:<reference>``: the framework slug and the reference the framework
publishes. A compliance assessment names its framework and carries the
assessment reference; this module joins the two into the raw value the contract
normalizes, and adds nothing when either is missing.
"""

from __future__ import annotations

import re
from typing import Any

CONTROL_KEY_FIELD = "controlKey"


def _framework_slug(framework: Any) -> str:
    """The lower-case slug of the framework a record names (its display name or its text)."""
    name = framework.get("str") if isinstance(framework, dict) else framework
    if not isinstance(name, str):
        return ""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def with_control_key(record: dict[str, Any]) -> dict[str, Any]:
    """``record`` plus its ``<framework>:<reference>`` control key, when it has both parts."""
    slug = _framework_slug(record.get("framework"))
    reference = record.get("ref_id")
    if not slug or not isinstance(reference, str) or not reference.strip():
        return record
    return {**record, CONTROL_KEY_FIELD: f"{slug}:{reference}"}


def with_control_keys(data: Any) -> Any:
    """``data`` with the control key added to each record of a list; anything else is unchanged."""
    if isinstance(data, list):
        return [with_control_key(r) if isinstance(r, dict) else r for r in data]
    return data
