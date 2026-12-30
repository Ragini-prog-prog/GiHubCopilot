# Draft PR: EPMCDMETST-84196 — Clear Free Wi-Fi while retaining Hotel

## Summary

Adds regression coverage for SC-01: clearing Free Wi-Fi while Hotel remains selected restores matching hotels without Wi-Fi in their original order. The change adds two automated cases and one manual case, and updates persistent SDLC guidance for scoped, human-approved runs; production code is unchanged.

## Branch and scope

- Repository: `Ragini-prog-prog/GiHubCopilot`
- Source: `feature/EPMCDMETST-84196-sdlc`
- Base: `feature/hitl-whitespace-scenario` at remote SHA `7b96d3d0a11d78a134064fd78a7a7bc7dd5b8197`, explicitly selected to exclude the already-existing whitespace scenario from this PR's added-test scope.
- Exactly two new automated cases: one unit and one integration; existing cases and production code remain unchanged.
- Draft PR scope: the 18 files below. Final staging and committed-diff verification must match this approved inventory before creation.
- Exclude `.vscode/settings.json`, `checkpoint.json`, `sdlc-report.html`, credentials, environment files, generated environments and unrelated changes. The checkpoint is a local audit record, not part of the proposed PR.

## Changes Made

| File | Proposed status vs base | Reason |
|---|---|---|
| `.github/agents/sdlc-orchestrator.agent.md` | Modified | Expand eight-stage contracts, HITL, scenario/test budget, manual cases and verified PR completion. |
| `.github/agents/requirements-agent.agent.md` | Modified | Support collaborative Jira/Confluence/Word requirements and post-approval requirements commits. |
| `.github/copilot-instructions.md` | Modified | Link repository rules to scoped instructions and orchestrator contracts. |
| `.github/instructions/sdlc-workflow.instructions.md` | Added | Persist scoped workflow, scenario budget, manual-case and compact checkpoint rules. |
| `.github/skills/sdlc-orchestration/SKILL.md` | Modified | Align stage contracts, test/manual limits, existing decision-list reuse and final PR verification. |
| `.github/skills/requirements-engineering/SKILL.md` | Modified | Align source handling, clarification, provenance and approved commit behavior. |
| `README.md` | Modified | Explain instructions layout, workflow operation and default one-scenario/four-case limits. |
| `docs/requirements.md` | Modified | Capture selected SC-01 requirements, accepted constraints and test/manual traceability. |
| `docs/architecture.md` | Modified | Describe existing components, diagram, original-list data flow and scenario risks. |
| `docs/design-review.md` | Modified | Record structured review, findings and current dispositions. |
| `docs/impl-plan.md` | Modified | Record prioritized dependencies, two-case allocation, manual work and stage gates. |
| `docs/implementation-notes.md` | Modified | Record actual implementation/test evidence and seven-area peer review. |
| `docs/manual-test-cases.md` | Added | Provide one SC-01 manual case with data, prerequisites, steps and expected results; Not Run. |
| `docs/verification-report.md` | Modified | Record actual unit/integration results, scenario count, document checks and limitations. |
| `tests/unit/test_filter_utils.py` | Modified | Add one before/after utility regression for clearing Wi-Fi, retained Hotel, ordering and nonmutation. |
| `tests/integration/test_accommodation_search.py` | Modified | Add one callback/service regression with original-list recomputation and complete criteria forwarding. |
| `docs/pr-template.md` | Modified | Provide this traceable draft body and unchecked reviewer checklist. |
| `CHANGELOG.md` | Modified | Record SC-01 evidence, manual documentation and persistent workflow changes. |

Persistent guidance defaults to one uncovered scenario, at most four new or changed automated cases across unit and integration, and manual coverage for the scenario and existing Playwright scenarios when applicable. It retains existing checkpoint run history and reuses the compact existing decision list rather than creating parallel approval arrays.

## Test Evidence

Stage 7 executed the following from the repository root in the project `.venv`; see [verification report](./verification-report.md) for all test names and assertions.

```powershell
& $env:ComSpec /c 'call .venv\Scripts\activate.bat && set PYTHONDONTWRITEBYTECODE=1 && python -c "import sys; print(sys.executable)" && python -m unittest tests.unit.test_filter_utils.FilterAccommodationsTests.test_clear_free_wifi_retains_hotel_and_original_order tests.integration.test_accommodation_search.AccommodationSearchTests.test_callback_clear_free_wifi_retains_hotel_and_original_order -v && python -m unittest discover -s tests -v'
```

```text
Focused SC-01 cases:
Ran 2 tests in 0.000s
OK

Full unittest suite (14 unit, 4 integration):
Ran 18 tests in 0.002s
OK
```

Exit code 0; no CI result is claimed. Manual execution is Not Run, not a passing result.

## Known Limitations

- Playwright tests/configuration: Not Found / not applicable; no rendered UI, browser or accessibility testing.
- No external accommodation integration, production changes, quantitative performance targets or comprehensive malformed-input validation.
- Manual SC-01 case is documented but Not Run.
- No formal dependency audit; no dependencies added or changed.
- Existing host-specific handoffs and permissions are not end-to-end tested by Python regressions; checkpoint is a local audit record, not an authorization boundary.
- Some stage documents retain historical gate wording; the local checkpoint records verification approval, but is excluded from the proposed PR.
- Local test evidence does not substitute for independent reviewer validation or GitHub CI.

## Reviewer Checklist

- [ ] Confirm the repository and source/base branches, including the existing-scenario baseline.
- [ ] Confirm exactly one added scenario and two new automated cases across both suites; existing tests and production behavior are preserved.
- [ ] Verify clearing only Wi-Fi retains Hotel, restores no-Wi-Fi hotels in original order and excludes non-hotels.
- [ ] Independently verify the recorded test evidence and input nonmutation.
- [ ] Review the manual case and explicitly acknowledge its Not Run status and Playwright absence.
- [ ] Review all seven peer-review areas and accept documented limitations.
- [ ] Confirm persistent workflow instructions and HITL gates without treating local checkpoint data as proof of authorization.
- [ ] Verify final file-by-file diff and changelog; exclude unrelated files, credentials and generated environments.
