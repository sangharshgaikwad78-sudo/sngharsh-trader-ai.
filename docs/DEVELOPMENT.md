# Development guide

## Requirements
- Python 3.10 or newer.
- No third-party packages are required for the current Python modules and unit tests.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Run the option-chain summary

```bash
python -m src.option_chain < examples/sample_option_chain.json
```

The input JSON must contain a non-empty `rows` array. Each row requires:
- `strike`: non-negative number
- `option_type`: `CE` or `PE`
- `oi`: non-negative open interest
- `change_oi`: signed change in open interest
- `ltp`: non-negative last traded price

The option-chain module calculates total CE/PE OI, total change in OI, PCR by OI, PCR by change in OI when the CE change denominator is positive, and a strike-wise summary. It validates required fields, option types, non-negative values, and duplicate contracts.

## Run the Greeks module

See [GREEKS.md](GREEKS.md) and [examples/sample_greeks.json](../examples/sample_greeks.json) for inputs, assumptions, and examples. The module is an educational European Black-Scholes-Merton implementation; its outputs depend on user-supplied assumptions and should not be treated as exchange prices or trading recommendations.

## Dashboard

Open [../web/index.html](../web/index.html) in a browser. The current dashboard is a static demonstration using sample values. It does not connect to an exchange or broker, and its displayed values are not live market data.

## Data and safety principles
- Keep raw inputs distinct from calculated values and explanatory interpretations.
- Record the source and timestamp whenever a real data provider is added.
- Display stale or unavailable data explicitly rather than silently reusing old values.
- Never commit broker tokens, API keys, passwords, or other secrets.
- Do not add order placement without a separate, explicit security and risk review.
