"""Black-Scholes-Merton option pricing, Greeks, and implied volatility.

Educational calculator for European options. Rates and dividend yields are
annual continuously compounded decimals; time is years; volatility is annual
decimal. This is not an exchange-grade pricing engine.
"""
from __future__ import annotations

import math
from typing import Any


class GreeksError(ValueError):
    pass


def _validate(spot: float, strike: float, years: float, volatility: float,
              rate: float, dividend_yield: float) -> None:
    values = (spot, strike, years, volatility, rate, dividend_yield)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
        raise GreeksError("All inputs must be numeric")
    if spot <= 0 or strike <= 0:
        raise GreeksError("spot and strike must be greater than zero")
    if years <= 0:
        raise GreeksError("years_to_expiry must be greater than zero")
    if volatility <= 0:
        raise GreeksError("volatility must be greater than zero")
    if not all(math.isfinite(float(v)) for v in values):
        raise GreeksError("All inputs must be finite")


def _cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def price_and_greeks(spot: float, strike: float, years_to_expiry: float,
                     volatility: float, rate: float = 0.06,
                     dividend_yield: float = 0.0,
                     option_type: str = "CE") -> dict[str, float]:
    """Return theoretical price and standard BSM Greeks.

    Delta is per one-unit move in spot. Theta is per calendar day.
    Vega and rho are per 1.00 (100 percentage-point) change, not per 1%.
    """
    _validate(spot, strike, years_to_expiry, volatility, rate, dividend_yield)
    if option_type not in ("CE", "PE"):
        raise GreeksError("option_type must be CE or PE")

    root_t = math.sqrt(years_to_expiry)
    d1 = (math.log(spot / strike) +
          (rate - dividend_yield + 0.5 * volatility ** 2) * years_to_expiry) / (volatility * root_t)
    d2 = d1 - volatility * root_t
    discount_q = math.exp(-dividend_yield * years_to_expiry)
    discount_r = math.exp(-rate * years_to_expiry)
    density = _pdf(d1)

    call_price = spot * discount_q * _cdf(d1) - strike * discount_r * _cdf(d2)
    put_price = strike * discount_r * _cdf(-d2) - spot * discount_q * _cdf(-d1)
    gamma = discount_q * density / (spot * volatility * root_t)
    vega = spot * discount_q * density * root_t
    if option_type == "CE":
        price = call_price
        delta = discount_q * _cdf(d1)
        theta_year = (-spot * discount_q * density * volatility / (2 * root_t)
                      - rate * strike * discount_r * _cdf(d2)
                      + dividend_yield * spot * discount_q * _cdf(d1))
        rho = strike * years_to_expiry * discount_r * _cdf(d2)
    else:
        price = put_price
        delta = discount_q * (_cdf(d1) - 1.0)
        theta_year = (-spot * discount_q * density * volatility / (2 * root_t)
                      + rate * strike * discount_r * _cdf(-d2)
                      - dividend_yield * spot * discount_q * _cdf(-d1))
        rho = -strike * years_to_expiry * discount_r * _cdf(-d2)

    return {
        "theoretical_price": price,
        "delta": delta,
        "gamma": gamma,
        "theta_per_day": theta_year / 365.0,
        "vega_per_1_00_volatility": vega,
        "rho_per_1_00_rate": rho,
        "d1": d1,
        "d2": d2,
    }


def implied_volatility(market_price: float, spot: float, strike: float,
                       years_to_expiry: float, rate: float = 0.06,
                       dividend_yield: float = 0.0,
                       option_type: str = "CE",
                       tolerance: float = 1e-8,
                       max_iterations: int = 200) -> float:
    """Find annual volatility by bisection against a market option premium."""
    if isinstance(market_price, bool) or not isinstance(market_price, (int, float)):
        raise GreeksError("market_price must be numeric")
    if not math.isfinite(float(market_price)) or market_price < 0:
        raise GreeksError("market_price must be finite and non-negative")
    if option_type not in ("CE", "PE"):
        raise GreeksError("option_type must be CE or PE")
    # Validate shared inputs independently of volatility.
    _validate(spot, strike, years_to_expiry, 0.2, rate, dividend_yield)
    if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)) or not math.isfinite(float(tolerance)) or tolerance <= 0:
        raise GreeksError("tolerance must be a finite number greater than zero")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations <= 0:
        raise GreeksError("max_iterations must be a positive integer")

    discount_q = math.exp(-dividend_yield * years_to_expiry)
    discount_r = math.exp(-rate * years_to_expiry)
    if option_type == "CE":
        lower = max(0.0, spot * discount_q - strike * discount_r)
        upper = spot * discount_q
    else:
        lower = max(0.0, strike * discount_r - spot * discount_q)
        upper = strike * discount_r
    if market_price < lower - tolerance or market_price >= upper:
        raise GreeksError(f"market_price must be in [{lower:.8f}, {upper:.8f})")

    low, high = 1e-6, 5.0
    for _ in range(max_iterations):
        mid = (low + high) / 2.0
        theoretical = price_and_greeks(
            spot, strike, years_to_expiry, mid, rate, dividend_yield, option_type
        )["theoretical_price"]
        if abs(theoretical - market_price) <= tolerance:
            return mid
        if theoretical > market_price:
            high = mid
        else:
            low = mid
    return (low + high) / 2.0


def analyze(payload: dict[str, Any]) -> dict[str, Any]:
    option_type = payload.get("option_type", "CE")
    spot = payload["spot"]
    strike = payload["strike"]
    years = payload["years_to_expiry"]
    rate = payload.get("rate", 0.06)
    dividend = payload.get("dividend_yield", 0.0)
    if "market_price" in payload:
        iv = implied_volatility(payload["market_price"], spot, strike, years,
                                rate, dividend, option_type)
        result = price_and_greeks(spot, strike, years, iv, rate, dividend, option_type)
        result["implied_volatility"] = iv
        result["implied_volatility_percent"] = iv * 100.0
        return result
    volatility = payload["volatility"]
    return price_and_greeks(spot, strike, years, volatility, rate, dividend, option_type)


def main() -> int:
    import json
    import sys
    try:
        payload = json.load(sys.stdin)
        result = analyze(payload)
        json.dump(result, sys.stdout, indent=2)
        sys.stdout.write("\\n")
        return 0
    except (json.JSONDecodeError, KeyError, GreeksError, TypeError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
