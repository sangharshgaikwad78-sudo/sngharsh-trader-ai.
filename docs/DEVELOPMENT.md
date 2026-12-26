# Running the first analytics module

Requirements: Python 3.10 or newer. No third-party packages are needed.

From the repository root:

```bash
python -m unittest discover -s tests -v
python -m src.option_chain < examples/sample_option_chain.json
```

The input JSON must contain a non-empty `rows` array. Each row requires:
- `strike`: non-negative number
- `option_type`: `CE` or `PE`
- `oi`: non-negative open interest
- `change_oi`: signed change in open interest
- `ltp`: non-negative last traded price

The module calculates total CE/PE OI, total change in OI, PCR by OI, PCR by change in OI (only when CE change in OI is positive), and a strike-wise summary.

This first version deliberately does not calculate IV or Greeks because those require additional contract and market inputs and clearly specified model assumptions.
