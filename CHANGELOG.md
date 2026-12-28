# Changelog

## Unreleased

- Migrated the accommodation filtering scaffold and its unit and service integration tests to Python.
- Added verification coverage for filter combinations, empty results, missing fields, input immutability, and callback-driven selection changes.
- Documented the requirements, proposed architecture, design review, implementation plan, and verification findings for EPMCDMETST-84196.
- Added workspace agents and skills for the SDLC workflow and configured GitHub and Jira MCP integration.

### Limitations

- A rendered UI, real accommodation data source, and Playwright coverage are not yet available.
- Input validation, result-set completeness, accessibility, and other review findings remain open; see [verification report](docs/verification-report.md).

### Workflow and regression

- Added an orchestrator instruction set for an eight-stage human-approved workflow with local decision recording.
- Added a focused Free Wi-Fi/Hotel case-and-whitespace regression test. The unit and integration suite passed 16 tests (13 unit, 3 integration).
- Host-specific handoffs remain unverified. UI, live data/API integration, pagination/result completeness, accessibility, locale policy, and malformed-input/data-contract risks remain unresolved; see [draft PR description](docs/pr-template.md) and [verification report](docs/verification-report.md).
