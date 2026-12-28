# Changelog

## Unreleased

- Updated pull request guidance to describe the actual branch diff and verification evidence.
- Migrated the accommodation filtering scaffold and its unit and service integration tests to Python.
- Added verification coverage for filter combinations, empty results, missing fields, input immutability, and callback-driven selection changes.
- Documented the requirements, proposed architecture, design review, implementation plan, and verification findings for EPMCDMETST-84196.
- Added workspace agents and skills for the SDLC workflow and configured GitHub and Jira MCP integration.

### Limitations

- A rendered UI, real accommodation data source, and Playwright coverage are not yet available.
- Input validation, result-set completeness, accessibility, and other review findings remain open; see [verification report](docs/verification-report.md).
