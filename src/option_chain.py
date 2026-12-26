"""Transparent, educational option-chain calculations.

Input rows use: strike, option_type (CE/PE), oi, change_oi, ltp.
No broker connection, prediction, or order placement is implemented.
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from typing import Any


class OptionChainError(ValueError):
    """Raised when option-chain input is malformed."""


def _number(row: dict[str, Any], key: str, *, nonnegative: bool = True) -> float:
    value = row.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise OptionChainError(f"{key} must be a number")
    value = float(value)
    if not math.isfinite(value):
        raise OptionChainError(f"{key} must be finite")
    if nonnegative and value < 0:
        raise OptionChainError(f"{key} cannot be negative")
    if key == "strike" and value == 0:
        raise OptionChainError("strike must be greater than zero")
    return value


def analyze_option_chain(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarize CE/PE open interest and change in OI by strike."""
    if not isinstance(rows, list) or not rows:
        raise OptionChainError("rows must be a non-empty list")

    totals = {
        "CE": {"oi": 0.0, "change_oi": 0.0},
        "PE": {"oi": 0.0, "change_oi": 0.0},
    }
    by_strike: dict[float, dict[str, dict[str, float]]] = defaultdict(dict)

    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise OptionChainError(f"row {index + 1} must be an object")
        option_type = row.get("option_type")
        if option_type not in ("CE", "PE"):
            raise OptionChainError(f"row {index + 1}: option_type must be CE or PE")
        strike = _number(row, "strike")
        oi = _number(row, "oi")
        change_oi = _number(row, "change_oi", nonnegative=False)
        ltp = _number(row, "ltp")
        key = (strike, option_type)
        if option_type in by_strike[strike]:
            raise OptionChainError(f"duplicate option contract at strike {strike} ({option_type})")
        by_strike[strike][option_type] = {
            "oi": oi,
            "change_oi": change_oi,
            "ltp": ltp,
        }
        totals[option_type]["oi"] += oi
        totals[option_type]["change_oi"] += change_oi

    ce_oi = totals["CE"]["oi"]
    pe_oi = totals["PE"]["oi"]
    ce_change = totals["CE"]["change_oi"]
    pe_change = totals["PE"]["change_oi"]

    pcr_oi = (pe_oi / ce_oi) if ce_oi else None
    pcr_change = (pe_change / ce_change) if ce_change > 0 else None

    strikes = []
    for strike in sorted(by_strike):
        contracts = by_strike[strike]
        ce = contracts.get("CE", {})
        pe = contracts.get("PE", {})
        strikes.append({
            "strike": strike,
            "ce_oi": ce.get("oi"),
            "pe_oi": pe.get("oi"),
            "ce_change_oi": ce.get("change_oi"),
            "pe_change_oi": pe.get("change_oi"),
            "ce_ltp": ce.get("ltp"),
            "pe_ltp": pe.get("ltp"),
        })

    return {
        "summary": {
            "total_ce_oi": ce_oi,
            "total_pe_oi": pe_oi,
            "total_ce_change_oi": ce_change,
            "total_pe_change_oi": pe_change,
            "pcr_oi": pcr_oi,
            "pcr_change_oi": pcr_change,
            "contracts_received": len(rows),
        },
        "by_strike": strikes,
        "notes": [
            "PCR (OI) = total PE open interest / total CE open interest.",
            "PCR (change OI) is shown only when total CE change in OI is positive.",
            "Missing CE/PE contracts at a strike are represented as null, not zero.",
            "These descriptive metrics do not predict market direction.",
        ],
    }


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        result = analyze_option_chain(payload.get("rows") if isinstance(payload, dict) else None)
        json.dump(result, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    except (json.JSONDecodeError, OptionChainError, AttributeError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
