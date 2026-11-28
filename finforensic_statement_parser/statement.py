"""Canonicalisation of bank statement rows."""

from __future__ import annotations

from datetime import datetime

FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%b-%Y")

def parse_date(value):
    text = str(value).strip()
    for fmt in FORMATS:
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    return None

def analyze(rows, threshold=None):
    result, rejected = [], []
    for i, row in enumerate(rows):
        raw = row.get("amount", row.get("Amount", "0"))
        try:
            amount = float(str(raw).replace(",", ""))
        except ValueError:
            rejected.append(i)
            continue
        date = parse_date(row.get("date", row.get("Date", "")))
        result.append({
            "index": i,
            "date": date,
            "description": row.get("description", row.get("narrative", "")),
            "amount": amount,
            "direction": "credit" if amount >= 0 else "debit",
        })
    return {"summary": f"{len(result)} rows normalised", "rows": result, "rejected": rejected}
