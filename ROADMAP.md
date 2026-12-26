# Roadmap

This roadmap describes intended work; it is not a claim that these features are already implemented.

## Phase 1 — foundations
- [x] Publish project purpose, scope, safety notes, and contribution guidance.
- [ ] Choose a supported language and framework based on a working prototype.
- [ ] Define data schemas and timestamp conventions.
- [ ] Add sample, non-live option-chain fixtures.

## Phase 2 — transparent analytics
- [ ] Implement and test OI and change-in-OI calculations.
- [ ] Implement and test PCR with explicit denominator/zero handling.
- [ ] Document IV and Greeks inputs, units, and limitations.
- [ ] Add data validation and stale-data warnings.

## Phase 3 — learning interface
- [ ] Build a basic dashboard for sample data.
- [ ] Explain each metric in beginner-friendly language.
- [ ] Show calculations and source timestamps beside outputs.

## Phase 4 — reliability
- [ ] Add automated tests and continuous integration.
- [ ] Add reproducible examples and screenshots.
- [ ] Review security, dependencies, and data-provider terms.

## Non-goals for the initial versions
- No automated order placement.
- No guaranteed-profit or prediction claims.
- No use of private credentials or broker tokens in source control.
