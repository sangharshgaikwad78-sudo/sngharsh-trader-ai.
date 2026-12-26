# Sangharsh Trader AI

An open-source learning project exploring explainable analysis of Indian index-options data, with an initial focus on option-chain metrics.

> **Project status: early-stage / documentation-first.** This repository is being set up. It does not currently provide verified trading signals, live broker connectivity, automated order execution, or a tested trading strategy.

## Goals

- Present option-chain concepts in a clear, beginner-friendly way.
- Explore open interest (OI), change in OI, put-call ratio (PCR), implied volatility (IV), and option Greeks.
- Separate observed market data from calculations, assumptions, and interpretations.
- Build risk-first educational tools that never place orders.
- Add tests and transparent documentation before any feature is described as production-ready.

## Planned architecture

1. **Data layer** — clearly sourced market data, timestamps, and data-quality checks.
2. **Analytics layer** — documented calculations for OI, PCR, IV, and Greeks.
3. **Explanation layer** — plain-language descriptions with uncertainty and limitations.
4. **User interface** — a simple dashboard for learning and reviewing data.
5. **Quality layer** — unit tests, sample fixtures, and reproducible examples.

See [ROADMAP.md](ROADMAP.md) for the development plan and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Safety and limitations

This project is for education and research only. Options trading involves substantial risk. Nothing in this repository is investment advice or a recommendation to buy or sell. Do not connect it to a live account or use it to place trades. Any future market-data integration must respect the provider's terms and clearly display data freshness.

## Current implementation

At this stage, the repository contains project documentation and a proposed roadmap. Features will be marked complete only after working code, tests, and documentation are committed.

## License

Released under the MIT License. See [LICENSE](LICENSE).
