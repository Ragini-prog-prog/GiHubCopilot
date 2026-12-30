# Implementation plan — SC-01

## Status and scope

**Stages 4, 5 and 6: approved. Stage 7: awaiting verification approval.** The `checkpoint.json` decision record contains these approvals. The approved implementation scope was limited to SC-01, exactly two new automated tests, one manual case, and a status-wording-only correction to `docs/requirements.md`.

SC-01 alone: start with Free Wi-Fi and Hotel active, clear only Free Wi-Fi, retain Hotel and reapply to the **original** results. Hotels without Wi-Fi must reappear in original relative order, while non-hotels remain excluded. The existing utility, service and callback support this without production changes. At planning time the transition was uncovered; the two added cases now pass. No tests were run during the planning stage itself.

Plan exactly **two** new or changed automated cases: one unit and one callback/service integration case. The absolute limit is four across both suites, counting parameterized cases; it is not permission to add a second scenario or exceed the two-case plan. Unchanged regression tests may run without consuming the budget. Any scope or budget change needs explicit approval.

References: SC-01; FR-01–FR-04, FR-06–FR-08; NFR-01–NFR-08; AC-01–AC-06; V-01–V-03; design findings DR-S3-01 and DR-S3-02.

## Gates and task dependencies

Stage 5 work and its test runs are complete as recorded below. Code review is recorded in `docs/implementation-notes.md`; verification-stage and PR work remain gated.

| ID | Priority | Prerequisites | Scope, expected outcome and acceptance | Verification / blocked reason |
|---|---|---|---|---|
| G4 | P0 | This plan presented | Human approval of task scope, ordering and verification; orchestrator records and reads back the decision before Stage 5. | **Approved** before implementation; the recorded decision is in the read-only checkpoint. |
| T1 | P0 | G4 | `docs/requirements.md`: resolve DR-S3-02 by correcting only status/provenance wording to reflect the recorded approval of the reviewed revision. Preserve requirements behavior and references; do not modify the checkpoint. | **Complete.** Only approval/status wording changed; requirements semantics and references are unchanged. |
| T2 | P0 | G4 | `tests/unit/test_filter_utils.py`: add exactly one `FilterAccommodationsTests.test_clear_free_wifi_retains_hotel_and_original_order` case, covering both states of SC-01 on the original list. Assert exact initial and cleared IDs, exclusion of the non-hotel, and unchanged original list and nested records. FR-01–FR-04, NFR-03–NFR-04, AC-01–AC-03, DR-S3-01. | **Complete.** The focused combined run passed this test; full suite passed (18 tests). Existing tests were not edited. |
| T3 | P0 | G4 | `tests/integration/test_accommodation_search.py`: add exactly one `AccommodationSearchTests.test_callback_clear_free_wifi_retains_hotel_and_original_order` case. Feed both complete criteria maps through `FilterPanel.handle_change`; its callback invokes `search_accommodations` with the original list each time. Assert forwarded criteria, exact ordered before/after IDs, non-hotel exclusion and unchanged input records. FR-03–FR-04, FR-06, AC-01–AC-03, DR-S3-01. | **Complete.** The focused combined run passed this test; assertions cover the two forwarded maps, original-list identity on both calls, ordered IDs and deep-copy nonmutation. |
| T4 | P1 | G4 | Create `docs/manual-test-cases.md` with **one** SC-01 case, requirements references, Python-scaffold prerequisites, the ordered data and numbered steps/expected results below; status **Not Run** until actually executed. Record Playwright tests/configuration **Not Found / not applicable**; no UI or browser steps. V-02, AC-06. | **Complete.** One manual case documented with concrete fixture and Python steps; correctly remains **Not Run**. Playwright tests/configuration recorded **Not Found / not applicable**. |
| T5 | P1 | T1, T2, T3, T4 | Activate `.venv`; run both targeted commands, then the unchanged full suite. Update `docs/implementation-notes.md` and this plan's task status with actual commands, results, limitations, and the two-case count. Keep prior-run evidence clearly separate from SC-01. AC-04–AC-06, V-01–V-02. | **Complete.** `.venv` activated through `activate.bat`; combined targeted run passed 2 tests and full suite passed 18 tests. PowerShell activation script was blocked by execution policy; see implementation notes. |
| G5 | P0 | T5 | Present the actual implementation diff, test evidence, documentation and unresolved issues for human implementation approval; orchestrator records and reads back the decision. | **Approved.** Recorded in the existing checkpoint decision list before code review. |
| T6 | P1 | G5 | Code review the actual diff against SC-01, existing behavior, security/secret exclusion, error handling, case budget, manual coverage and applicable dependency evidence; record findings and dispositions in `docs/implementation-notes.md`. No production edit is planned. | Provide file/line evidence and classify each review area, including not applicable or unverified where appropriate. Blocking findings return to implementation for fixes and re-review within approved scope. |
| G6 | P0 | T6 | Human approval of code review and finding dispositions, recorded and read back by the orchestrator. | Verification is blocked until approval and blocking findings are resolved. |
| T7 | P1 | G6 | Verify requirements-to-tests/docs traceability, run targeted and full suite using the commands below, inspect the actual diff and case count, manual status and Playwright absence; update `docs/verification-report.md` with actual evidence and unverified areas. Check `docs/pr-template.md` against V-03 and flag stale prior-run content for Stage 8. | Record exact commands, outputs/counts and failures; no UI or external integration claim. A failure returns to implementation and affected review/verification. Additional cases require scope approval even if under the absolute maximum. |
| G7 | P0 | T7 | Human approval of verification report and document checks; orchestrator records and reads back the decision. | PR preparation is blocked by failed verification, unresolved blocking findings or absent approval/persistence. |
| T8 | P2 | G7 | Prepare `docs/pr-template.md` and `CHANGELOG.md` from the actual approved diff and evidence. PR body: Summary, file-by-file Changes Made, actual Test Evidence, Known Limitations and an unchecked Reviewer Checklist. Review exact file scope and repository/source/base branches. V-03, AC-05–AC-06. | Check against the final diff and verification report; do not reuse prior scenario results as SC-01 evidence. No commit, push or PR during preparation. |
| G8 | P0 | T8 | Obtain and record explicit final approval of the PR body, changelog, exact file scope, branches and proposed draft PR, then required host confirmations. | Commit/push/PR creation is blocked until approval, persistence, host permissions and confirmations are available. |
| T9 | P2 | G8 | Only after the final gate, commit approved remaining files, push the confirmed source branch and create a draft PR after checking for an existing one. Verify its URL, number, branches and draft status; orchestrator records the actual outcome. | Stop on missing access, changed scope, host confirmation failure or failed PR verification/persistence; reconcile an existing PR rather than duplicate it. Do not commit `checkpoint.json` unless explicitly approved. |

## SC-01 test and manual-case specification

Use the following concrete, ordered data for the manual case; the two automated cases may use the same fixture locally without changing existing tests:

```python
accommodations = [
    {"id": "hotel-no-wifi-1", "propertyType": "Hotel", "amenities": ["Pool"]},
    {"id": "hotel-wifi-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
    {"id": "apartment-wifi", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
    {"id": "hotel-no-wifi-2", "propertyType": "Hotel", "amenities": []},
    {"id": "hotel-wifi-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
]
```

Manual SC-01 prerequisites: repository root, activated project `.venv`, Python standard library, and the existing `FilterPanel` and `search_accommodations` imports; retain an independent deep copy of the input. No server or UI is required.

1. Construct the ordered list, a results collection, and a `FilterPanel` callback that appends `search_accommodations(accommodations, criteria)` for each supplied criteria map.
2. Call `handle_change` with `{"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}`. Expect IDs `["hotel-wifi-1", "hotel-wifi-2"]`.
3. Clear only the amenity by calling `handle_change` with `{"amenities": [], "propertyTypes": ["Hotel"]}`. Reuse the original `accommodations`, **not** the first filtered result. Expect IDs `["hotel-no-wifi-1", "hotel-wifi-1", "hotel-no-wifi-2", "hotel-wifi-2"]`; `apartment-wifi` remains excluded.
4. Compare the original input and nested records to the deep copy; expect no mutation. In the manual artifact record execution as **Not Run** unless actually performed, then record actual evidence honestly.

Automated cases should assert both exact ID lists and the input comparison; integration should also capture and assert the two forwarded maps. The empty amenities list is the clear operation, not a second scenario. Existing regressions cover other combinations, normalization, missing/invalid data and empty results; preserve them rather than adding unrelated cases.

## Verification commands and actual outcomes

The PowerShell activation script was blocked by the local execution policy. The project environment was then activated in `cmd.exe` using `activate.bat`; `PYTHONDONTWRITEBYTECODE=1` was set for both runs. From the repository root, the actual command was:

```powershell
& $env:ComSpec /c 'call .venv\Scripts\activate.bat && set PYTHONDONTWRITEBYTECODE=1 && python -c "import sys; print(sys.executable)" && python -m unittest tests.unit.test_filter_utils.FilterAccommodationsTests.test_clear_free_wifi_retains_hotel_and_original_order tests.integration.test_accommodation_search.AccommodationSearchTests.test_callback_clear_free_wifi_retains_hotel_and_original_order -v && python -m unittest discover -s tests -v'
```

Actual output identified `.venv\Scripts\python.exe`; the combined focused run passed **2 tests** (`Ran 2 tests in 0.001s`, `OK`), and the full suite passed **18 tests** (`Ran 18 tests in 0.002s`, `OK`). The manual case was not run.

## Conditional paths and external blockers

- **Current gate:** human verification approval is required before PR-stage work. The orchestrator maintains the checkpoint decision record.
- If an SC-01 test exposes a production defect or a material requirements/design gap, stop and request clarification and renewed affected-stage approval before any production change. No production edit is authorized by this plan.
- If the wording-only DR-S3-02 correction triggers a required downstream re-review, obtain the applicable renewed approval; do not change behavior or silently treat an earlier revision's approval as approval of new content.
- Each downstream gate requires actual human approval and successful persistence. Final delivery additionally depends on host confirmations, Git/GitHub access and verified PR creation. These are future dependencies, not claims that they are currently available.
- No rendered UI, Playwright tests/configuration, external accommodation integration or accessibility verification is claimed. Any future UI or external integration requires separate scope and review.
