# IV and Greeks calculator

The `src/greeks.py` module implements the European Black-Scholes-Merton model.

## Input
Provide `spot`, `strike`, `years_to_expiry`, and either:
- `volatility` as an annual decimal (0.20 = 20%), to calculate theoretical price and Greeks; or
- `market_price`, to estimate implied volatility (IV) by bisection and calculate Greeks at that IV.

Optional inputs: `rate` (annual continuously compounded decimal; default 0.06), `dividend_yield` (default 0), and `option_type` (`CE` or `PE`, default `CE`).

## Output conventions
- Delta: price change per one-unit change in spot.
- Gamma: change in delta per one-unit change in spot.
- Theta: per calendar day (annual theta divided by 365).
- Vega: per 1.00 volatility change (100 percentage points); divide by 100 for a one-volatility-point estimate.
- Rho: per 1.00 rate change (100 percentage points).

## Run
```bash
python -m unittest discover -s tests -v
python -m src.greeks < examples/sample_greeks.json
```

## Important model limitations
This is a basic European Black-Scholes-Merton calculator, not an exchange-grade Indian index-options model. It does not model American exercise, discrete dividends, volatility smiles/skews, transaction costs, liquidity, taxes, or changing rates. The sample expiry input is illustrative only; enter the actual time to expiry in years. Model outputs are educational estimates, not trading signals or investment advice.
