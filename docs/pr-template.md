# Draft pull request: Accommodation search filtering

## Summary

This change migrates the accommodation filtering scaffold and its tests to Python while preserving the Free Wi-Fi and Hotel filtering workflow. It also documents requirements and design decisions and provides agents and skills for the SDLC workflow; the real UI and data integration remain future work.

Jira: [EPMCDMETST-84196](https://jiraeu.epam.com/browse/EPMCDMETST-84196).

## Changes Made

The local workspace is not a Git repository, so the following is a **proposed file inventory**, not a verified added/modified diff. Confirm every file and classification against the eventual PR base; do not include `.env` or `.venv`.

- `src/__init__.py` - expose the Python scaffold's public API.
- `src/components/__init__.py` and `src/components/filter_panel.py` - provide the callback-only filter panel.
- `src/services/__init__.py` and `src/services/accommodation_service.py` - provide the filtering service boundary.
- `src/utils/__init__.py` and `src/utils/filter_utils.py` - implement pure amenity and property-type filtering.
- `tests/__init__.py`, `tests/unit/__init__.py`, and `tests/integration/__init__.py` - make the test directories discoverable.
- `tests/unit/test_filter_utils.py` - verify filter behavior and input edge cases.
- `tests/integration/test_accommodation_search.py` - verify service and callback integration.
- `package.json` - run Python tests and retain ES module support for the Jira launcher.
- `README.md` - document the Python scaffold and test command.
- `.gitignore` and `.env.example` - exclude local secrets and environment artifacts and provide a credential-free configuration template.
- `.mcp.json`, `.vscode/settings.json`, and `scripts/start-jira-mcp.js` - configure MCP connections and the local Jira launcher.
- `.github/copilot-instructions.md` - align workspace guidance with the Python test setup.
- `.github/agents/requirements-agent.agent.md`, `.github/agents/architecture-agent.agent.md`, `.github/agents/design-reviewer.agent.md`, and `.github/agents/implementation-planning.agent.md` - define requirements, architecture, design-review, and planning roles.
- `.github/agents/implementation-agent.agent.md`, `.github/agents/code-reviewer.agent.md`, `.github/agents/verify.agent.md`, and `.github/agents/pull-request.agent.md` - define implementation, peer-review, verification, and PR roles.
- `.github/skills/requirements-engineering/SKILL.md`, `.github/skills/architecture-recommendation/SKILL.md`, `.github/skills/design-review/SKILL.md`, and `.github/skills/implementation-planning/SKILL.md` - define requirements-through-planning workflows.
- `.github/skills/accommodation-filtering/SKILL.md`, `.github/skills/code-review/SKILL.md`, `.github/skills/verification/SKILL.md`, and `.github/skills/pull-request/SKILL.md` - define implementation and review-through-PR workflows.
- `.github/hooks/pre-commit.json` - retain the existing test hook configuration; verify its inclusion against the actual diff.
- `.github/prompts/design-review.prompt.md`, `.github/prompts/implement-feature.prompt.md`, and `.github/prompts/verify-change.prompt.md` - retain existing workflow prompts; verify their inclusion against the actual diff.
- `docs/requirements.md` - record the Jira story and traceable acceptance criteria.
- `docs/architecture.md` and `docs/design-review.md` - record the proposed architecture and unresolved findings.
- `docs/impl-plan.md` and `docs/implementation-notes.md` - record dependencies, implementation status, and limitations.
- `docs/verification-report.md` - record test evidence and unverified areas.
- `docs/pr-template.md` and `CHANGELOG.md` - provide this draft PR description and unreleased changelog.

## Test Evidence

Run in the workspace virtual environment with Python 3.15.0:

```text
& '.\.venv\Scripts\python.exe' -m unittest discover -s tests -v
Ran 15 tests in 0.000s
OK
```

See [verification-report.md](./verification-report.md) for the test scope and limitations. No CI results are available.

## Known Limitations

- No rendered UI, production controller, or external accommodation service was found; Playwright, browser accessibility, real API failures, and end-to-end flows remain unverified.
- Result-set completeness, pagination, supported options, invalid-input behavior, and locale policy are unresolved. Malformed criteria may be ignored and invalid result sets may appear empty.
- The design review does not yet approve end-to-end implementation; security and dependency vulnerability audits remain outstanding.
- The requested final output document was not identified, so its content quality remains unverified.
- The target GitHub repository has no base branch, this workspace has no Git history, and prior write attempts returned 404. A valid diff and write access must be verified before creating the PR.

## Reviewer Checklist

- [ ] Confirm the target repository, base branch, source branch, and complete file-by-file diff.
- [ ] Review requirements traceability and resolve the open design and result-completeness decisions.
- [ ] Review invalid-input handling, missing-field behavior, and outstanding security concerns.
- [ ] Run unit and integration tests and review actual test evidence.
- [ ] Verify UI, Playwright, accessibility, and external integration when those components exist.
- [ ] Review dependency pinning, vulnerability audit results, and secret exclusion.
- [ ] Confirm changelog accuracy and document remaining risks before approval.
