# Copilot Repository Instructions

## Project

This repository implements accommodation search and filtering. The primary domain behavior is filtering properties by amenities and property types.

## SDLC Workflow

Repository-wide rules live in this file. File-scoped workflow guidance lives in [instructions/sdlc-workflow.instructions.md](instructions/sdlc-workflow.instructions.md). The complete stage contracts live in [agents/sdlc-orchestrator.agent.md](agents/sdlc-orchestrator.agent.md). Editing these configuration files alone does not authorize running the workflow.

When implementing this project, follow these steps and keep the corresponding documents current:

1. Requirements: `docs/requirements.md`
2. Architecture: `docs/architecture.md`
3. Design review: `docs/design-review.md`
4. Implementation plan: `docs/impl-plan.md`
5. Implementation notes: `docs/implementation-notes.md`
6. Verification: `docs/verification-report.md`
7. Pull request summary: `docs/pr-template.md`

## Engineering Rules

- Keep filtering behavior in pure, independently testable utilities.
- Keep external data access behind services.
- Components must not contain data-fetching or business-filtering logic.
- Preserve existing behavior unless the Jira story requires a change.
- Use descriptive names and keep modules small.
- Add or update unit and integration tests for every behavior change.
- Document assumptions and security or accessibility concerns.
- Do not fabricate Jira IDs, API contracts, dates, or test results.

## Commands

- Activate the project Python environment before running tests.
- Tests: `python -m unittest discover -s tests -v`
- There is no development server in the current scaffold.

## Conventions

- Application logic and tests use Python and the standard-library `unittest` runner.
- The Jira MCP launcher remains a JavaScript ES module.
- Playwright UI tests are deferred until a real UI exists.
- Filter criteria use exact, case-insensitive string matching.
