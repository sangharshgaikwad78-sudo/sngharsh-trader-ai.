# Roadmap

This roadmap distinguishes implemented prototype features from future work. Planned items are not claims of current functionality.

## Phase 1 — foundations
- [x] Publish project purpose, scope, safety notes, and contribution guidance.
- [x] Define a Python project structure and sample JSON inputs.
- [x] Add documentation for local development and the analytics modules.
- [x] Add a browser-based dashboard using clearly labelled sample data.

## Phase 2 — transparent analytics
- [x] Implement option-chain totals for CE/PE open interest and change in OI.
- [x] Implement PCR by OI and guarded PCR by change in OI.
- [x] Add strike-wise option-chain summaries and input validation.
- [x] Add an educational Black-Scholes-Merton prototype for theoretical pricing, Greeks, and implied volatility.
- [x] Add unit tests and example inputs for the implemented calculations.

## Phase 3 — learning interface
- [x] Build a basic dashboard for sample data.
- [ ] Add beginner-friendly explanations for every displayed metric.
- [ ] Show calculation breakdowns and explicit source timestamps in the interface.
- [ ] Improve accessibility and add dashboard screenshots to the documentation.

## Phase 4 — reliability and data integration
- [x] Add an automated test workflow for pushes and pull requests.
- [ ] Verify and document CI results for the current default branch.
- [ ] Add broader edge-case and numerical validation tests.
- [ ] Design a provider-neutral live market-data adapter with freshness indicators.
- [ ] Review data-provider terms, dependency security, and operational failure handling.

## Non-goals for the current prototype
- No automated order placement or broker integration.
- No guaranteed-profit, signal accuracy, or market-prediction claims.
- No storing broker credentials, API keys, or personal tokens in source control.
- No claim that sample dashboard data is live market data.
