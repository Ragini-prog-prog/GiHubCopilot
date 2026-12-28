---
name: sdlc-orchestration
description: Coordinate the eight SDLC agents with a recorded human decision after each stage.
---

# SDLC Orchestration

Use this skill when running the project's eight-stage SDLC workflow. Work on one scenario per run unless the user explicitly selects more.

## Stages

Run these existing agents in this exact order:

1. `Requirements Agent` - capture the Jira issue and selected scenario.
2. `Architecture Agent` - identify the minimal architecture impact.
3. `Design Reviewer` - review the proposed design and outstanding risks.
4. `Implementation Planning Agent` - plan the smallest necessary change and tests.
5. `Implementation Agent` - make the approved implementation and test changes.
6. `Code Reviewer` - review the actual changes and report findings.
7. `Verify Agent` - run relevant checks and record actual evidence.
8. `Pull Request Agent` - prepare the PR description, changelog, and reviewer checklist; do not create or push a PR before stage 8 approval.

Delegate each stage to its named agent when available. Run stages serially and wait for each result. If a required agent or tool is unavailable, stop and report the blocker instead of silently substituting an agent or skipping a stage.

## Checkpoint and approval

- Use the workspace-root `checkpoint.json`. Before starting, read it and preserve existing run history; never overwrite another run or fabricate a decision. If it is missing, create a run for the explicitly requested issue, scenario, and branch. If it is malformed or belongs to a different active run, stop and ask the user.
- The checkpoint records `current_stage`, `status`, and an append-only `decisions` array. Each decision records `stage`, `decision` (`approved` or `rejected`), and the actual UTC `recorded_at`. Record no credentials, private reasoning, or sensitive personal information.
- Before asking for approval, persist `status: awaiting_approval` for the current stage and present a concise result, evidence, and unresolved blockers.
- Use an interactive approval control with explicit **Approve** and **Reject** choices. If the host supports `request_agent_handoff`, both choices should return to `SDLC Orchestrator`, not directly to the next agent; the resumed orchestrator must record the decision before doing any further work. Otherwise use the host's structured question tool, if available.
- Persist each explicit approval or rejection before continuing. On approval, advance to the next stage only after the checkpoint write succeeds. On rejection, record it, stop, and ask what to revise; after revision, request a new decision for the same stage.
- Cancellation, dismissal, ambiguous or free-text answers, failed writes, and absent interactive controls are not approvals. Stop without advancing. Never record a decision that the human did not make.
- On resume, inspect the checkpoint and relevant artifacts. An `awaiting_approval` stage must not be rerun or advanced unless the human supplies an explicit decision. Do not rely solely on remembered chat state.
- Approval is specific to the stage and does not authorize unrelated changes or override open design blockers. Before any external write, follow the host's own permission and confirmation flow.
- After stage 8 approval, create a draft PR only if a real diff, base branch, permissions, and required host confirmations are available. Record the outcome and URL, or stop and report the blocker.

These are agent instructions, not a tamper-proof authorization system. The checkpoint is a local audit record, not proof of identity or a security boundary.
