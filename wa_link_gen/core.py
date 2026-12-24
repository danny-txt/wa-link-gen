"""Generate WhatsApp click-to-chat (wa.me) links.

Small Indonesian shops put a WhatsApp order link everywhere: Instagram
bio, marketplace description, printed QR.  The link only works when the
phone number is in full international format with no ``+``, spaces, or
leading zero — which is exactly how customers never write it.  This
module normalizes local numbers (``0812-3456-7890``) and builds the
link, including an optional prefilled message.
"""

from __future__ import annotations

import csv
import io
import re
from urllib.parse import quote

_NON_DIGIT = re.compile(r"\D")


def normalize_phone(phone: str, default_country: str = "62") -> str:
    """Normalize a phone number to digits-only international format.

    >>> normalize_phone("0812-3456-7890")
    '6281234567890'
    >>> normalize_phone("+62 812 3456 7890")
    '6281234567890'
    """
    digits = _NON_DIGIT.sub("", phone)
    if digits.startswith("00"):
        digits = digits[2:]
    if digits.startswith("0"):
        digits = default_country + digits[1:]
    elif not digits.startswith(default_country) and len(digits) <= 12:
        # Bare local number without trunk zero, e.g. 81234567890.
        digits = default_country + digits
    if not 9 <= len(digits) <= 15:
        raise ValueError(f"phone number looks invalid: {phone!r}")
    return digits


def wa_link(phone: str, message: str = "", default_country: str = "62") -> str:
    """Build a ``https://wa.me/<number>`` link with optional message."""
    number = normalize_phone(phone, default_country)
    link = f"https://wa.me/{number}"
    if message:
        link += f"?text={quote(message)}"
    return link


def links_from_csv(content: str, message_template: str = "") -> list[dict[str, str]]:
    """Build links for every row of a CSV with ``name`` and ``phone`` columns.

    ``message_template`` may contain ``{name}``.  Rows with invalid
    numbers are returned with an ``error`` key instead of raising, so one
    bad row does not lose the whole batch.
    """
    reader = csv.DictReader(io.StringIO(content))
    if reader.fieldnames is None or "phone" not in reader.fieldnames:
        raise ValueError("CSV must have a 'phone' column")
    results: list[dict[str, str]] = []
    for row in reader:
        name = (row.get("name") or "").strip()
        phone = (row.get("phone") or "").strip()
        try:
            message = message_template.format(name=name) if message_template else ""
            results.append(
                {"name": name, "phone": phone, "link": wa_link(phone, message)}
            )
        except ValueError as exc:
            results.append({"name": name, "phone": phone, "error": str(exc)})
    return results
