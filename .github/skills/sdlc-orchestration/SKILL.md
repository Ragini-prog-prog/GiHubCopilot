---
name: sdlc-orchestration
description: Coordinate the eight SDLC agents with a recorded human decision after each stage.
---

# SDLC Orchestration

Use this skill when running the project's eight-stage SDLC workflow. Inspect existing coverage and add exactly one uncovered scenario per run unless the user explicitly overrides this default. Add/modify at most four automated cases total across unit and integration tests; the existing regression suite may still be executed in full. Count parameterized cases too.

Create `docs/manual-test-cases.md` for the added scenario and missing manual coverage of existing Playwright scenarios. Include concrete data, steps, expected results and truthful execution status. If no Playwright tests exist, record Not Found / not applicable rather than inventing UI tests. Pass the scenario/test budget/manual-case constraints to every stage.

## Stages

Run these existing agents in this exact order:

1. `Requirements Agent` - read the Jira, Confluence, or Word story; clarify functional and non-functional requirements with the human; document them in `docs/requirements.md`; commit only that file after requirements approval.
2. `Architecture Agent` - document components, responsibilities, component diagrams, technology choices, and data flow in `docs/architecture.md`, traced to approved requirements.
3. `Design Reviewer` - record risks, gaps, and proposed/agreed decisions in `docs/design-review.md`; correct `docs/architecture.md` before implementation.
4. `Implementation Planning Agent` - document prioritized, dependency-ordered tasks, tests, and explicit blockers in `docs/impl-plan.md`.
5. `Implementation Agent` - make the approved implementation and test changes.
6. `Code Reviewer` - review correctness, security, error handling, test coverage, clarity, duplication, and dependency safety; record returned findings in `docs/implementation-notes.md`.
7. `Verify Agent` - verify unit/integration behavior and the identified final output document; record actual evidence in `docs/verification-report.md`.
8. `Pull Request Agent` - prepare `docs/pr-template.md` and `CHANGELOG.md`, then create and verify a real GitHub draft PR after stage 8 approval.

Delegate each stage to its named agent when available. Run stages serially and wait for each result. If a required agent or tool is unavailable, stop and report the blocker instead of silently substituting an agent or skipping a stage.

Use the detailed stage contracts in `.github/agents/sdlc-orchestrator.agent.md`. Relay clarification questions through the host's structured question tool. Fix blocking findings through the responsible stage agent and repeat affected reviews and approvals; never silently change approved scope.

## Checkpoint and approval

- Use the workspace-root `checkpoint.json`. Before starting, read it and preserve existing run history; never overwrite another run or fabricate a decision. If it is missing, create a run for the explicitly selected source, scenario, and verified branch; a non-Jira source does not require an invented issue key. If it is malformed or belongs to a different active run, stop and ask the user.
- The checkpoint records `current_stage`, `status`, and the existing `decisions` array. Reuse existing fields and this list; do not create parallel approval/rejection or new history lists. Append compact actual decisions with `stage`, `decision` (`approved` or `rejected`), and UTC `recorded_at`; add run/revision references only as needed. Preserve already-existing history. Record no credentials, private reasoning, or sensitive personal information.
- Before asking for approval, persist `status: awaiting_approval` for the current stage and present a concise result, evidence, and unresolved blockers.
- Use an interactive approval control with explicit **Approve** and **Reject** choices. If the host supports `request_agent_handoff`, both choices should return to `SDLC Orchestrator`, not directly to the next agent; the resumed orchestrator must record the decision before doing any further work. Otherwise use the host's structured question tool, if available.
- Persist each explicit approval or rejection before continuing. On approval, advance to the next stage only after the checkpoint write succeeds. On rejection, record it, stop, and ask what to revise; after revision, request a new decision for the same stage.
- Cancellation, dismissal, ambiguous or free-text answers, failed writes, and absent interactive controls are not approvals. Stop without advancing. Never record a decision that the human did not make.
- On resume, inspect the checkpoint and relevant artifacts. An `awaiting_approval` stage must not be rerun or advanced unless the human supplies an explicit decision. Do not rely solely on remembered chat state.
- If an explicit approval is already persisted but a post-approval action is unfinished, reconcile the reviewed revision and that action rather than requesting or inventing a duplicate decision. Changes to approved inputs require renewed approval of affected outputs.
- Read back and validate every checkpoint state change. Record stage artifacts, evidence, blockers, reviewed revisions, the requirements commit SHA, and the verified PR outcome without deleting existing fields or history.
- Approval is specific to the stage and does not authorize unrelated changes or override open design blockers. Before any external write, follow the host's own permission and confirmation flow.
- After stage 8 approval, create a draft PR only if a real diff, base branch, permissions, and required host confirmations are available. Record the outcome and URL, or stop and report the blocker.
- Stage 8 approval must explicitly cover the final description, changelog, file scope, commit/push, repository, and source/base branches. Delegate creation back to `Pull Request Agent` in the same stage; check for an existing PR on resume, verify the GitHub result, and mark completion only after its checkpoint write succeeds.

These are agent instructions, not a tamper-proof authorization system. The checkpoint is a local audit record, not proof of identity or a security boundary.
