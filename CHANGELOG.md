# Changelog

## Unreleased

### SC-01 regression and workflow preparation

- Added one unit and one integration case for clearing only Free Wi-Fi while retaining Hotel, checking restored original order and nonmutation; no production code changed. The Stage 7 focused run passed 2/2 and the full suite passed 18/18.
- Documented one SC-01 manual case, **Not Run**. Playwright tests/configuration were **Not Found / not applicable**.
- Updated persistent SDLC guidance to default to one uncovered scenario and at most four new or changed automated cases, require manual-case coverage, and reuse the compact existing checkpoint decision list while preserving history.
- Prepared an evidence-backed draft PR description covering the scenario and workflow documentation.

### Existing scaffold (historical baseline)

- Migrated the accommodation filtering scaffold and its unit and service integration tests to Python.
- Added verification coverage for filter combinations, empty results, missing fields, input immutability, and callback-driven selection changes.
- Documented the requirements, proposed architecture, design review, implementation plan, and verification findings for EPMCDMETST-84196.
- Added workspace agents and skills for the SDLC workflow and configured GitHub and Jira MCP integration.

### Limitations

- A rendered UI, real accommodation data source, and Playwright coverage are not yet available.
- Input validation, result-set completeness, accessibility, and other review findings remain open; see [verification report](docs/verification-report.md).

### Workflow and regression (historical baseline)

- Added an orchestrator instruction set for an eight-stage human-approved workflow with local decision recording.
- Previously added a focused Free Wi-Fi/Hotel case-and-whitespace regression test. Its historical baseline suite passed 16 tests (13 unit, 3 integration); this is not SC-01 evidence.
- Host-specific handoffs remain unverified. UI, live data/API integration, pagination/result completeness, accessibility, locale policy, and malformed-input/data-contract risks remain unresolved; see [draft PR description](docs/pr-template.md) and [verification report](docs/verification-report.md).
