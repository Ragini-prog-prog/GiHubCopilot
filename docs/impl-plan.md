# Implementation plan

## Basis and status

This plan follows [requirements.md](./requirements.md), [architecture.md](./architecture.md), and [design-review.md](./design-review.md) for Jira epic EPMCDMETST-84196.

The current Python scaffold has a pure filter utility, a service that delegates to it, and unit and service-integration tests. `FilterPanel` only forwards a callback; there is no rendered UI, controller, or external data source. The review records that the design is **not yet approved for end-to-end implementation**. P0-4 is complete; other tasks remain open. The user requested migrating the scaffold and tests to Python and deferring Playwright until a UI exists.

**Priority:** P0 resolves correctness and approval blockers; P1 delivers the selected integration; P2 verifies and closes the work. Dependencies are task IDs, not implied by priority or table order.

## P0 - Decisions and independently actionable work

| ID | Task and expected outcome | Prerequisites | Status |
|---|---|---|---|
| P0-1 | Confirm the search source, ownership, record contract, completeness, pagination, and representative result sizes. Agree whether a complete result set can be filtered locally or whether source-side filtering is needed. Addresses DR-01. | None | Ready to request from search/data owner; external decision. |
| P0-2 | Agree supported filter options, invalid criteria and malformed-record handling, error versus empty-result behavior, and locale/case-comparison policy. Preserve current utility behavior unless a change is explicitly agreed. Addresses DR-02, DR-03, DR-05, DR-07. | None | Ready to request from product/data owners; external decisions. |
| P0-3 | Identify the UI host and agree filter interactions, clearing behavior, accessible feedback, and accessibility standard. Addresses DR-04. | None | Ready to request from product/UI owners; external decision. |
| P0-4 | Inspect and run the existing unit and service-integration tests as a baseline. Record the command and actual result; do not claim UI or external integration is tested. | None | Complete: `npm.cmd test` passed 6 tests. |
| P0-5 | Review the decisions from P0-1, P0-2, and P0-3 against the requirements and architecture; record required design updates and obtain explicit approval to proceed with end-to-end implementation. | P0-1, P0-2, P0-3 | Blocked on decisions and reviewer/stakeholder approval. |

## P1 - Implementation and focused tests

| ID | Task and expected outcome | Prerequisites | Status |
|---|---|---|---|
| P1-1 | With the approved contract, identify the necessary changes to the existing filter utility and service. Preserve pure filtering, case-insensitive exact matching, amenity AND, property-type OR, group AND, and result order. Do not rewrite behavior already implemented. Add focused unit tests for any changed behavior and the review's missing cases, including exact non-substring matching, property-type OR, and filtered-order preservation. Addresses DR-06. | P0-2, P0-4, P0-5 | Blocked on policy, baseline, and approval. |
| P1-2 | Implement the agreed boundary for receiving or acquiring results. Only add an external data service if the chosen source requires one. Validate according to the agreed contract, surface failures separately from empty results, and, if retrieval is asynchronous, prevent stale responses from replacing current results. Add focused boundary/service tests. Addresses DR-01, DR-02, DR-05. | P0-1, P0-2, P0-5 | Blocked on source and validation decisions and approval. |
| P1-3 | Implement the agreed search orchestration for the chosen filtering path. For complete local results, recompute from the original result set whenever criteria change; for source-side filtering, use the agreed contract rather than filtering a partial page. Keep fetching and business-filter logic out of components. Add focused controller/integration tests. | P0-1, P0-2, P0-3, P0-5, P1-1, P1-2 | Blocked on decisions, approval, filtering contract, and result boundary. |
| P1-4 | Integrate accessible filter controls and results with the chosen UI host and orchestration. Cover Free Wi-Fi, Hotel, both together, changes and clearing, and distinct empty and error states according to agreed interactions. Keep components free of fetching and business-filtering logic. Add focused UI/integration tests. Addresses DR-04. | P0-3, P0-5, P1-3 | Blocked on UI decisions, approval, and orchestration. |

## P2 - Verification and handoff

| ID | Task and expected outcome | Prerequisites | Status |
|---|---|---|---|
| P2-1 | Run targeted unit, service/controller, and UI integration tests for the implemented path, then run `python -m unittest discover -s tests -v` and any agreed host-UI checks. Add Python Playwright UI tests once a real UI exists. Verify Free Wi-Fi, Hotel, combined criteria, case-insensitive exact matching, group semantics, unfiltered order, clearing, and agreed invalid/error cases. Record actual results in `docs/verification-report.md`. | P1-1, P1-2, P1-3, P1-4 | Blocked on implementation and its tests. |
| P2-2 | Verify keyboard operation, labels, accessible result/error feedback, and safe rendering in the selected UI; assess data access and credentials against the agreed integration. Measure representative result sizes and verify pagination/completeness for the chosen filtering path. Record evidence and remaining risks. | P0-1, P0-3, P1-2, P1-3, P1-4 | Blocked on source/UI decisions and integration. |
| P2-3 | Update implementation notes and PR summary with the actual changes, verification results, design decisions, and unresolved risks. Request review; do not claim completion for outstanding blockers. | P2-1, P2-2 | Blocked on verification and risk assessment. |

## Dependency summary

- **Can start now:** P0-1 through P0-3 can proceed independently; P0-4 is complete.
- **Approval gate:** P0-5 follows the three decision tasks. End-to-end implementation must not proceed as if the design were approved before this gate is satisfied.
- **Implementation path:** after the applicable decisions and approval, P1-1 and P1-2 can proceed in parallel; P1-3 depends on both, and P1-4 depends on P1-3.
- **Conditional integration:** P1-2 may be a validated supplied-results boundary rather than a new external service. Source-side filtering is conditional on P0-1; no API contract is assumed here.
- **Release checks:** P2-1 and P2-2 can run after their listed prerequisites; P2-3 depends on both. Git commit or PR work also requires a usable repository and write permissions, which remain unresolved for this workspace.

## Stage 4 — selected mixed-case and whitespace regression

| ID | Task and expected outcome | Prerequisites | Status / blockers |
|---|---|---|---|
| S4-1 | Add one focused unit test in `tests/unit/test_filter_utils.py` for the approved scenario: criteria and record values for `Free Wi-Fi` and `Hotel` contain mixed case and surrounding whitespace; a hotel with Free Wi-Fi matches, and negative cases for the amenity side and property-type side are excluded. Preserve the existing utility behavior and do not change `src/`. | Plan approval | Complete: focused test added; no production changes. |
| S4-2 | Run the focused unit test and the existing full unit and integration suite. Record actual pass/fail evidence; do not expand UI, data-source, or controller work. | S4-1 | Complete: focused test passed; full suite passed 16 tests. See implementation notes for commands and results. |

**External blockers for this limited scenario:** None identified. Existing source/UI/data/locale blockers recorded in P0 and DR-01 through DR-07 remain open but are not prerequisites for the focused in-memory regression test. No API, UI host, or source change is planned. The existing integration suite remains part of verification; no duplicate integration test is proposed for this unchanged behavior.
