---
name: requirements-engineering
description: Read Jira work items and create traceable, testable requirements without inventing missing behavior.
---

# Requirements Engineering

Use this skill when turning a Jira work item into project requirements or updating `docs/requirements.md`.

## Workflow

1. Read the issue directly through the Jira MCP tool using its key.
2. Record the issue key, link, type, status, and requirement-bearing description.
3. Separate:
   - requirements explicitly stated in the Jira issue;
   - testable acceptance criteria inferred from those requirements;
   - repository conventions that constrain implementation;
   - unresolved questions and assumptions.
4. Keep the requirements implementation-neutral and trace each acceptance criterion to a suggested verification.
5. Update `docs/requirements.md`; do not update architecture, design, implementation, or verification documents as part of requirements capture.
6. Commit only `docs/requirements.md` when explicitly requested and when a Git repository is available. If no Git repository exists, leave the file updated and report that a commit could not be created.

## Accuracy rules

- Do not present inferred behavior or repository conventions as Jira requirements.
- Do not invent API contracts, UI copy, dates, test results, or story details.
- Write unknown behavior as an open question.
- Avoid copying personal data from Jira that is not needed to define requirements.
- Preserve repository-level requirements and existing behavior unless the Jira issue explicitly changes them.
