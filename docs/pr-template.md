# Draft pull request: Free Wi-Fi/Hotel whitespace normalization regression

## Summary

Adds a focused regression test confirming that the existing accommodation filter matches Free Wi-Fi and Hotel values despite case differences and surrounding whitespace, including negative cases for each filter. Adds an eight-stage human-approval workflow and documents its limitations and verification evidence.

## Branch and scope

- Base: `main`
- Source: `feature/hitl-whitespace-scenario`
- The unrelated `.vscode/settings.json` modification is intentionally excluded. `checkpoint.json` is local workflow/run-state data and is not proposed for this PR.

## Changes made

| File | Change |
|---|---|
| `README.md` | Document the human-approved workflow and host-dependent handoff behavior. |
| `docs/architecture.md` | Record the regression scope and traceability. |
| `docs/design-review.md` | Record the review and unresolved risks. |
| `docs/impl-plan.md` | Record the regression-test plan and status. |
| `docs/implementation-notes.md` | Record the added test and its results. |
| `docs/requirements.md` | Identify the scenario as user-selected, not an explicit Jira requirement. |
| `docs/verification-report.md` | Record verification evidence and limitations. |
| `tests/unit/test_filter_utils.py` | Test case and whitespace normalization, with a match and separate nonmatches. |
| `.github/agents/sdlc-orchestrator.agent.md` | Add orchestrator role instructions. |
| `.github/skills/sdlc-orchestration/SKILL.md` | Add stage, checkpoint, and approval instructions. |
| `docs/pr-template.md` | Document the change, evidence, and reviewer checklist. |
| `CHANGELOG.md` | Record the regression and workflow changes. |

## Test evidence

Executed locally:

```text
$env:PYTHONDONTWRITEBYTECODE='1'; .\.venv\Scripts\python.exe -m unittest discover -s tests -v
Ran 16 tests in 0.001s
OK
```

The suite contains 13 unit tests and 3 integration tests. The integration coverage exercises only the local callback/service scaffold. No CI result is available.

## Known limitations and risks

- Host-specific approval controls, VS Code handoff buttons, and automatic agent routing were not exercised; host handoffs remain unverified.
- There is no rendered UI, production controller, live accommodation data source/API, or confirmed pagination/result-completeness contract. UI, Playwright, accessibility, live integration, and end-to-end behavior remain unverified.
- Data/source contracts, malformed-input and invalid-result policies, supported options, locale-sensitive matching, and other design-review risks remain unresolved. This regression does not resolve them or establish release readiness.
- No CI result or reviewer approval is claimed.

## Reviewer checklist

- [ ] Confirm the target repository, base/source branches, and final committed file diff.
- [ ] Review the selected behavior and confirm whether whitespace normalization is an intended requirement.
- [ ] Review test coverage and independently verify the recorded test evidence.
- [ ] Resolve or explicitly accept the outstanding data-contract, input-validation, option, and locale risks.
- [ ] Verify host handoffs, UI/accessibility, and external integration when those capabilities are available.
- [ ] Confirm excluded local/unrelated files stay out of the PR and review the final changelog.
