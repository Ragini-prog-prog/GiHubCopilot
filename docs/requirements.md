# Requirements — approved revision

## Source and provenance

- **Jira:** [EPMCDMETST-84196](https://jiraeu.epam.com/browse/EPMCDMETST-84196) — Epic, Open.
- **Summary:** Enable travelers to efficiently find preferred accommodations by filtering search results based on amenities and property types.
- **User story:** As a traveler, I want to filter accommodation search results by amenities (Free Wi-Fi) and property type (Hotel), so that I can quickly find properties matching my preferences.
- **Source verification:** The orchestrator reports directly retrieving the issue with `jira_get_issue`. This requirements stage did not independently retrieve it. Jira provides no detailed acceptance criteria or non-functional requirements.
- **Approval:** This revision is approved for the SC-01 scope. The recorded workflow decision is in `checkpoint.json`; approval does not expand the selected scope.

## Selected scope

**SC-01 — Clear Free Wi-Fi, retain Hotel:** Starting with both Free Wi-Fi and Hotel active, clear only Free Wi-Fi. Hotel remains active, and hotels without Wi-Fi reappear in their original relative order alongside other matching hotels.

This is the **one** scenario selected by the human, not a detailed acceptance criterion stated in Jira. No second added scenario or full-story implementation is in scope. Existing behavior below is preserved as regression, not introduced as new functionality.

## Requirements and decisions

### Source facts

| ID | Requirement |
|---|---|
| FR-01 | Accommodation results can be filtered by the Free Wi-Fi amenity. |
| FR-02 | Accommodation results can be filtered by the Hotel property type. |

### Human-confirmed decisions

| ID | Requirement |
|---|---|
| FR-03 | Start SC-01 with Free Wi-Fi and Hotel applied together. |
| FR-04 | Clear only Free Wi-Fi while retaining Hotel; reapply the remaining criterion to the original results so hotels without Wi-Fi reappear in original order. |
| FR-06 | Scope is the existing Python utility, service and callback scaffold; no rendered UI or external integration is required. |
| FR-07 | Preserve the existing empty-list result when no accommodations match. |
| FR-08 | Preserve existing invalid/missing-data handling; nonempty unmatched string filters remain active rather than being ignored. Report discovered gaps for review. |

### Preserved non-functional and repository constraints

| ID | Constraint | Provenance |
|---|---|---|
| NFR-01 | Match exactly after trimming surrounding whitespace and case-insensitive normalization; do not use substring or locale-sensitive matching. | Repository convention and human confirmation |
| NFR-02 | Use AND within amenities, OR across property types, and AND between the groups. Preserve other existing option values. | Existing behavior and human confirmation |
| NFR-03 | Preserve the relative order of retained input records; do not sort. | Existing behavior and human confirmation |
| NFR-04 | Do not mutate the input list or accommodation records when filtering. | Existing behavior and human confirmation |
| NFR-05 | Preserve existing input validation and invalid/missing-data behavior, including the handling of `None` criteria. | Existing behavior and human confirmation |
| NFR-06 | No new quantitative performance or availability targets are requested. | Human confirmation |
| NFR-07 | Do not expose secrets in outputs or commits. | Human confirmation and repository rules |
| NFR-08 | UI accessibility is not applicable to this Python-only scope. | Human confirmation |

## Inferred acceptance criteria and verification traceability

These criteria operationalize SC-01 and the confirmed constraints; they are not Jira-stated detailed criteria. The planned unit and integration cases are the only new or modified automated cases, and both cover SC-01.

| ID | Requirements | Acceptance criterion | Suggested verification |
|---|---|---|---|
| AC-01 | FR-01, FR-02, FR-03, NFR-02 | With Free Wi-Fi and Hotel active, the initial results contain only hotels matching Free Wi-Fi. | SC-01 unit and callback/service integration cases; manual case |
| AC-02 | FR-04, NFR-03 | After clearing only Free Wi-Fi, Hotel remains active. All hotels from the original input, including those without Wi-Fi, appear in their original relative order; non-hotels remain excluded. | SC-01 unit and callback/service integration cases; manual case |
| AC-03 | FR-06, NFR-04 | The scenario operates through the existing Python scaffold and does not mutate the original list or records. | SC-01 cases and input comparison; existing nonmutation regression |
| AC-04 | FR-07, FR-08, NFR-01, NFR-02, NFR-05 | Existing normalization, combination, empty-result, invalid/missing-data and unmatched-filter behavior is preserved. | Existing regression suite unchanged; inspect relevant behavior and report gaps |
| AC-05 | NFR-06, NFR-07, NFR-08 | No new quantitative targets or UI accessibility claims are introduced; outputs and committed files exclude secrets. | Requirements and final output review; commit-scope inspection |
| AC-06 | V-01, V-02, V-03 | Verification respects the single scenario and test budget; manual and final-output artifacts satisfy the criteria below without claiming unexecuted results. | Count actual changed cases; inspect manual and output documents against evidence |

## Verification and artifact requirements

- **V-01 — Automated budget:** Plan exactly two new or modified automated cases total: one unit case and one callback/service integration case, both for SC-01. The absolute maximum is four across unit and integration, counting parameterized cases. The existing regression suite may run unchanged and does not consume this budget.
- **V-02 — Manual cases:** During implementation, create or update `docs/manual-test-cases.md` for SC-01. Include scenario/requirement references, prerequisites, concrete ordered input data containing Wi-Fi and non-Wi-Fi hotels and a non-hotel, numbered Python-scaffold steps, and expected results before and after the clear. Mark each case **Not Run** until actually executed. Do not invent UI steps. Existing Playwright tests/config: **Not Found / not applicable** based on the parent and repository filename searches; do not invent Playwright coverage.
- **V-03 — Final output:** The later `docs/pr-template.md` must contain Summary, file-by-file Changes Made, actual Test Evidence, Known Limitations, and an unchecked Reviewer Checklist. It must be accurate, traceable and consistent with approved requirements, the actual diff and verification report.

## Scope and exclusions

- **In scope:** SC-01, its two planned automated cases, its implementation-stage manual documentation, and preservation of existing behavior.
- **Excluded:** Any second new scenario; rendered UI, browser testing, external integrations, new service contracts, sorting, new quantitative targets, and work on tests, manual cases, production code or other stage artifacts during this requirements stage.

## Existing evidence

- `tests/unit/test_filter_utils.py` contains coverage for individual and combined filters, normalization, exact matching, order, missing/invalid data, empty results and input nonmutation.
- `tests/integration/test_accommodation_search.py` covers the callback/service scaffold, combined filters and reapplying changed or fully cleared criteria. Its existing clear case does not exercise clearing only Free Wi-Fi while retaining Hotel with non-Wi-Fi hotels reappearing.
- `src/utils/filter_utils.py`, `src/services/accommodation_service.py`, and `src/components/filter_panel.py` provide the existing utility, service and callback scaffold. The callback forwards supplied criteria; the service applies them to supplied results.
- Test files were inspected, not executed for this draft. No passing results are claimed.

## Assumptions and open questions

- The original results are the input supplied before filtering; reapplication uses that input, not a new data fetch.
- No unresolved material question has been identified from the confirmed scope. Escalate newly discovered ambiguities rather than assuming behavior.

**Approved requirements input for SC-01.** Implementation work is limited to the approved implementation plan; this status correction does not change requirement semantics.
