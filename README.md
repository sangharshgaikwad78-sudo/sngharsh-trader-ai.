# Sangharsh Trader AI

An open-source learning project exploring explainable analysis of Indian index-options data, beginning with option-chain metrics.

> **Project status: early-stage prototype.** The first Python analytics module is implemented with sample input and unit tests. This is not a production trading system.

## Current working feature

The Python module in `src/option_chain.py` summarizes:
- Total CE and PE open interest (OI).
- Total change in OI for CE and PE.
- Put-call ratio (PCR) by OI.
- PCR by change in OI when the CE change denominator is positive.
- Strike-wise CE/PE OI, change in OI, and LTP.

It validates required fields, option types, non-negative OI/LTP/strike values, and duplicate contracts. See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for setup and usage, and [examples/sample_option_chain.json](examples/sample_option_chain.json) for sample input.

## Run locally

Python 3.10+ is required. No third-party dependencies are needed.

```bash
python -m unittest discover -s tests -v
python -m src.option_chain < examples/sample_option_chain.json
```

## IV and Greeks prototype

A second module, `src/greeks.py`, provides a basic European Black-Scholes-Merton theoretical price, Delta, Gamma, daily Theta, Vega, Rho, and implied-volatility estimate from a market premium. See [docs/GREEKS.md](docs/GREEKS.md) and [examples/sample_greeks.json](examples/sample_greeks.json). This model has important assumptions and is educational only.

## Goals

- Explain option-chain concepts in beginner-friendly language.
- Separate observed market data from calculations, assumptions, and interpretations.
- Build risk-first educational tools that do not place orders.
- Add tests and transparent documentation before describing features as production-ready.

See [ROADMAP.md](ROADMAP.md) for planned work and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Safety and limitations

This project is for education and research only. Options trading involves substantial risk. Nothing here is investment advice or a recommendation to buy or sell. No live broker connection, automated order execution, or market prediction is implemented. Do not place trades based on this project. Any future market-data integration must respect provider terms and clearly display data freshness.

## License

Released under the MIT License. See [LICENSE](LICENSE).
