# Accommodation Search & Filtering

Framework-neutral Python scaffold for filtering accommodation search results by amenities and property types. Node.js is retained for the Jira MCP launcher.

## Initial Feature

The initial story covers:

- Filtering by `Free Wi-Fi`
- Filtering by property type `Hotel`
- Combining both filters
- Preserving unfiltered result order

## Project Structure

- [`.github/copilot-instructions.md`](.github/copilot-instructions.md) - repository-wide engineering instructions
- [`.github/instructions/`](.github/instructions/) - file-scoped instructions, including [SDLC workflow guidance](.github/instructions/sdlc-workflow.instructions.md)
- `.github/agents/` - orchestrator and specialized stage agents
- `.github/skills/` - reusable stage workflows
- `.github/prompts/` and `.github/hooks/` - reusable prompts and configured lifecycle hooks
- `src/` - application components, services, utilities, and exports
- `tests/` - unit and integration tests
- `docs/` - Agentic SDLC documentation
- `scripts/` - supporting tooling, including the Jira MCP launcher
- `checkpoint.json` - local SDLC run state and human decision history
- `CHANGELOG.md` - user-visible change history

## Getting Started

Create and activate a Python virtual environment, then run:

```powershell
python -m unittest discover -s tests -v
```

The tests use Python's standard library. Playwright UI tests are deferred because this scaffold has no rendered UI.

## SDLC Documents

Implementation follows the documents in `docs/` from requirements through pull-request preparation.

## Human-approved SDLC workflow

Select **SDLC Orchestrator** in a compatible Copilot session to coordinate the eight existing agents. The orchestrator requests an explicit approval or rejection after each stage and records decisions in the workspace-root `checkpoint.json` before advancing. If an interactive approval control is unavailable or the checkpoint cannot be saved, it stops.

Provide a Jira issue key/URL, Confluence page/export, or Word document path and the selected scope. The orchestrator clarifies missing requirements, repository/source/base branches, and the final output document to verify. It runs Requirements, Architecture, Design Review, Implementation Planning, Implementation, Code Review, Verification, and Pull Request in order, using the detailed contracts in [.github/agents/sdlc-orchestrator.agent.md](.github/agents/sdlc-orchestrator.agent.md).

By default, each run adds exactly one uncovered scenario and no more than four new/changed automated cases total across unit and integration tests. Manual cases are documented for the new scenario and for existing Playwright scenarios missing manual coverage; absent Playwright tests are reported as Not Found. Existing regression tests remain intact and may all be run.

Requirements are committed only after their approval. Review rejections and renewed approvals reuse the existing checkpoint decision list without adding parallel approval/rejection lists. The final gate covers the PR description, changelog, file scope, commit/push, and target branches; after approval and host confirmations, the Pull Request Agent creates and verifies a GitHub draft PR. A prepared template alone is not completion. Resuming a run uses persisted decisions and checks for an existing PR to avoid duplicates. Source readers, agent delegation, and GitHub write access must be available; missing capabilities are reported as blockers.

Approval controls and handoffs depend on the host. For VS Code Agent Host handoff buttons, enable `chat.agentHost.handoffs.enabled` in user settings and start a new session. The checkpoint is an editable local audit record, not a tamper-proof authorization mechanism.
