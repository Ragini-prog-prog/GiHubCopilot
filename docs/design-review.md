# Design review — SC-01: clear Free Wi-Fi, retain Hotel

## Scope, evidence, and outcome

This Stage 3 review is limited to the approved SC-01 change: start with Free Wi-Fi and Hotel active, clear only Free Wi-Fi, and reapply the remaining Hotel criterion to the original ordered accommodation list. Wi-Fi and non-Wi-Fi hotels must be returned in their original relative order; non-hotels must remain excluded.

Reviewed:

- `docs/requirements.md`, `docs/architecture.md`, and the prior `docs/design-review.md`
- `checkpoint.json` read-only for recorded decisions and scope
- `src/utils/filter_utils.py`, `src/services/accommodation_service.py`, and `src/components/filter_panel.py`
- `tests/unit/test_filter_utils.py` and `tests/integration/test_accommodation_search.py`
- Applicable repository instructions and the Design Review skill
- Repository filename/content searches for Playwright tests or configuration

No production code, tests, requirements, checkpoint, or manual-test artifact was changed. Tests were not run. No behavior is claimed as implemented by this review. The checkpoint records approval for the revised requirements and SC-01 architecture; the requirements document itself still says the revision is awaiting approval (see DR-S3-02).

**Outcome:** No blocker is established in the existing Python design or in its ability to implement SC-01. The behavior is directly supported by existing filtering semantics, but the specific transition lacks automated coverage. The review does not authorize implementation; await human design-review approval.

## Findings

| ID | Severity | Evidence and impact | Concrete disposition |
|---|---|---|---|
| DR-S3-01 | Major | `filter_accommodations` applies the active criteria to the list supplied on each call and preserves input order. With only `propertyTypes: ["Hotel"]`, its current logic includes Wi-Fi and non-Wi-Fi hotels and excludes non-hotels. However, the unit tests do not exercise this SC-01 transition, and the integration test `test_callback_can_reapply_changed_and_cleared_filters_to_original_results` changes property types and then clears all; its data has no non-Wi-Fi hotel. A regression that retains stale Wi-Fi criteria or reapplies to the prior filtered result would therefore not be caught for SC-01. | At implementation, add exactly the planned two SC-01 automated cases: one unit case and one callback/service integration case. Each should cover the initial combined criteria and then only Hotel applied to the original ordered list, asserting the initial result, reappearance/order of non-Wi-Fi hotels, and exclusion of a non-hotel. Do not add another scenario or exceed the two planned cases (four is the absolute suite-change maximum); leave existing regression tests unchanged. |
| DR-S3-02 | Minor | The read-only checkpoint records the revised requirements as approved (reviewed revision `05343EDA669DAEDAF14BD0128A76D6D65094CE2E3486878B0EAC7F7393F400F5`) and the SC-01 architecture as approved. In contrast, `docs/requirements.md` labels that revision “awaiting approval” and says prior approvals do not approve it. This makes the approval provenance contradictory in the reviewed artifacts, even though the checkpoint is the workflow decision record. | Do not alter the checkpoint or requirements in this review. Reconcile the requirements document’s status with the recorded decision in an authorized documentation update before relying on it as an implementation-stage approval record. This is an artifact consistency issue, not a defect in the filtering design. |

## Design assessment

### Scope and component boundaries

The architecture confines SC-01 to the existing utility, service, and callback scaffold. `FilterPanel.handle_change` forwards the supplied criteria; it is not a state manager or rendered UI. `search_accommodations` delegates the supplied records and criteria; it does not fetch data. `filter_accommodations` contains the filtering logic. The caller supplies the complete remaining criteria and the original results after a change.

This is the appropriate boundary for SC-01. No UI, controller, new production abstraction, external integration, or additional filter-clearing scenario is required. Reapplying Hotel to the old filtered output would be incorrect because removed non-Wi-Fi hotels could not reappear.

### Correctness and data contract

Static inspection shows the current utility:

- Returns `[]` for a non-list result set; raises `TypeError` for `criteria=None`; treats a non-mapping criteria value as empty criteria.
- Uses trimmed, `str.lower()`-normalized exact string matches. Selected amenities combine with AND; property types combine with OR; the two groups combine with AND. Empty normalized groups are inactive.
- Treats non-mapping records as empty mappings, and missing fields do not match active criteria. A nonempty unmatched criterion remains active and produces no match.
- Builds a new result list in input order without modifying the supplied list or records.

Those existing semantics support the selected transition without a production behavior change. Preserve them; this review does not propose a broader invalid-data contract.

### Errors, security, performance, and accessibility

The current scaffold is in-memory and has no data-fetch, persistence, logging, credential, or external-service boundary. No new security surface is introduced by the recommended scenario. Preserve current invalid/missing-data behavior; do not add an error channel or validation abstraction without a separately approved need.

Filtering is a straightforward pass over the supplied records. No scale target or performance measurement is specified, so no optimization or quantitative claim is recommended. There is no rendered interface; UI accessibility is not applicable to this Python-only scope. If either a UI or external acquisition is proposed later, review its own accessibility, error, security, and performance contracts separately.

### Testability and verification

The utility can be tested directly with the before/after criteria, while the integration path can verify criteria forwarding through `FilterPanel`, service delegation, and reuse of the original list. Keep the suite unchanged except for the exactly two planned SC-01 cases (one unit, one integration); the broader four-case figure is a maximum, not a target.

The implementation stage must document the SC-01 manual case with ordered input data, steps, expected before/after results, and **Not Run** until execution. Playwright tests/configuration: **Not Found / not applicable** in the repository search; do not invent browser or UI coverage.

Automated tests were not run for this review. Manual execution, the two planned automated cases, and all runtime behavior remain unverified.

## Disposition of the previous review

- The prior concern about a controller/UI implication is resolved by the current SC-01 architecture: it now documents only the existing caller/callback, service, and utility path.
- The prior request for tests of both independent clear directions and clear-all is superseded by the narrower approved scope. Only Free Wi-Fi clearing while retaining Hotel is in scope; do not add cases for clearing Hotel or for clear-all.
- The prior normalization wording concern is resolved: architecture documents `str.lower()` normalization, not Unicode case-folding.
- The unmatched-option behavior is settled by the requirements: unmatched nonempty values remain active. Preserve it.
- Earlier conditional recommendations about future external hosts, UI, or asynchronous fetching do not establish current requirements and are not new findings for this scope.

## Decision and remaining status

**Blockers:** None identified for the approved SC-01 Python design.

**Unresolved:** The requirements artifact’s approval-status wording conflicts with the checkpoint record (DR-S3-02). The SC-01 transition also still needs the two planned tests and implementation-stage manual documentation; this is a coverage/verification gap, not evidence that current filtering logic fails.

No tests were executed and no implementation is approved by this document. Await human approval of this design review before advancing.

## Current disposition

The preceding assessment records Stage 3, not the current execution state. Human design and implementation approvals are recorded in `checkpoint.json`. DR-S3-01 was addressed by the two SC-01 tests, and DR-S3-02 by the authorized requirements-status correction. Code review was approved; Stage 7 test evidence is in [verification-report.md](./verification-report.md). Manual execution remains Not Run.
