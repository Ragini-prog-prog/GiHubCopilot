---
name: requirements-engineering
description: Collaboratively capture functional and non-functional requirements from Jira, Confluence, or Word without inventing missing behavior.
---

# Requirements Engineering

Use this skill when turning a Jira, Confluence, or Word User Story into project requirements or updating `docs/requirements.md`.

## Workflow

1. Read the authoritative story source. For Jira, use the Jira MCP tool with its key. For Confluence or Word, use an available reader or request an accessible export/text; do not invent a Jira key or substitute another story.
2. Record the source reference and requirement-bearing description. For Jira, also record the issue key, link, type, and status.
3. Separate:
   - requirements explicitly stated in the source;
   - decisions confirmed through human clarification;
   - testable acceptance criteria inferred from those requirements;
   - repository conventions that constrain implementation;
   - unresolved questions and assumptions.
4. Ask the human to clarify material ambiguities, directly through a structured question tool or via the orchestrator when delegated. Capture functional and measurable non-functional requirements with stable IDs; keep them implementation-neutral and trace each acceptance criterion to a suggested verification.
5. Update `docs/requirements.md`; do not update architecture, design, implementation, or verification documents as part of requirements capture.
6. In an orchestrated run, return a draft and wait for explicit requirements approval; commit only `docs/requirements.md` when the orchestrator requests the post-approval action. A standalone explicit user commit request also authorizes committing that file. Verify scope, follow repository commit conventions, return the actual SHA, and do not push. If Git or commit creation is unavailable, report the blocker.

## Accuracy rules

- Do not present inferred behavior or repository conventions as source requirements.
- Do not invent API contracts, UI copy, dates, test results, or story details.
- Write unknown behavior as an open question.
- Avoid copying personal data from the source that is not needed to define requirements.
- Preserve repository-level requirements and existing behavior unless the story explicitly changes them.
