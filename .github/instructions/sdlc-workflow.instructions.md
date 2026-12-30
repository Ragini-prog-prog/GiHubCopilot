---
description: Maintain SDLC artifacts and human-approved orchestration consistently
applyTo: ".github/agents/**/*.md,.github/skills/**/*.md,docs/**/*.md,checkpoint.json,CHANGELOG.md"
---

# SDLC workflow instructions

## Responsibilities and file placement

- `.github/copilot-instructions.md` contains repository-wide engineering rules.
- `.github/instructions/` contains file-scoped instructions; keep them consistent with repository rules.
- `.github/agents/` defines the orchestrator and eight specialized agents.
- `.github/skills/` contains reusable stage workflows.
- `.github/prompts/` contains reusable user-facing prompts.
- `.github/hooks/` contains configured lifecycle hooks; do not treat them as proof of human approval.
- `docs/` contains requirements, architecture, design review, implementation plan, implementation notes, verification report, and PR description.
- `src/` contains application code; `tests/` contains unit and integration tests.
- `scripts/` contains supporting tooling, including the Jira MCP launcher.
- Workspace-root `checkpoint.json` is the local run/decision audit record; `CHANGELOG.md` records user-visible changes.

## During an explicitly requested SDLC run

Default to exactly one uncovered scenario after inspecting existing tests. Add or modify no more than four automated cases total across unit/integration suites (including parameterized cases); running existing tests does not consume this budget. Obtain explicit approval before changing this scope.

Document manual cases in `docs/manual-test-cases.md` for the new scenario and any existing Playwright scenarios lacking them. Include data, steps, expected results, and Not Run status until executed. If Playwright tests are absent, record Not Found / not applicable without inventing UI coverage.

1. Use `SDLC Orchestrator` and its detailed stage contracts. Run Requirements Agent, Architecture Agent, Design Reviewer, Implementation Planning Agent, Implementation Agent, Code Reviewer, Verify Agent, and Pull Request Agent serially.
2. Read the authoritative Jira, Confluence, or Word source. Clarify functional and non-functional requirements with the human; distinguish source facts, confirmed decisions, assumptions, and open questions.
3. Keep each stage's document traceable to approved inputs. Do not write production code before requirements, architecture, design review, and implementation planning are approved.
4. Obtain explicit human approval or rejection after every stage using an interactive control. Only the orchestrator records decisions and advances the run.
5. Persist and read back checkpoint state before dependent actions. Reuse existing status/stage fields and the existing decision list with compact entries; do not add parallel approval/rejection or new history lists. Preserve existing decisions and prior run history. Rejection, cancellation, unavailable controls, and failed writes never authorize advancement.
6. Commit only approved requirements after the requirements gate. Commit/push remaining approved files and create a GitHub draft PR only after the final gate and required host confirmations.
7. Record actual unit/integration test and output-document evidence. Include Summary, Changes Made, Test Evidence, Known Limitations, and Reviewer Checklist in the PR description.
8. Verify the GitHub PR result and persist its URL/outcome before claiming completion. Report missing tools, permissions, failed checks, or unresolved decisions as blockers.

## When maintaining workflow configuration

- Editing an agent, skill, instruction, or prompt does not start an SDLC run or authorize commits, pushes, or PR creation.
- Keep agent names, stage order, artifact paths, checkpoint fields, and approval semantics consistent across related files.
- Preserve existing checkpoints and unrelated worktree changes; never fabricate decisions or verification evidence.
- Use links to the detailed orchestrator contracts rather than duplicating the entire workflow in every file.
