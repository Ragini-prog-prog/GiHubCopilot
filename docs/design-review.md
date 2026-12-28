# Design review

## Scope and outcome

Reviewed [requirements.md](./requirements.md), [architecture.md](./architecture.md), the existing filter utility, service, callback-only panel, and unit and integration test sources. No production code was changed and no tests were run for this documentation review.

**Outcome: changes recommended; not approved for end-to-end implementation yet.** The filter utility and service provide a useful separation of concerns, but the result-set contract, UI integration, and data validation need decisions or verification before an end-to-end design can be finalized.

## Findings

| ID | Severity | Evidence and impact | Disposition |
|---|---|---|---|
| DR-01 | Blocker | The architecture does not establish whether the supplied results are complete or paginated. Filtering a single page in memory can hide matching accommodations on other pages, contradicting the user goal. | Confirm result-set scope with the search/data owner. Apply local filtering only to a complete relevant result set; otherwise agree a source-side filtering contract before promising complete results. See the architecture's data-boundary safeguards. |
| DR-02 | Major | `src/utils/filter_utils.py` returns `[]` for non-list results; invalid criteria lists normalize to empty, while `None` criteria can throw. The existing service forwards inputs directly, so invalid data can appear as no matches or remove an active filter. | Propose validation at the orchestration/data boundary and explicit error reporting, with successful empty results kept distinct. Preserve the utility's current behavior until a separately scoped behavior change is agreed and tested. |
| DR-03 | Major | The Accommodation Filtering skill says to ignore values outside the supported option set, but the current utility accepts any non-empty value and the architecture does not specify where supported options are defined or validated. Unknown criteria can therefore yield no results. | Confirm the authoritative option set and unsupported-value behavior. Do not silently drop non-empty criteria without agreement; document the current mismatch and resolve it with targeted tests. |
| DR-04 | Major | `FilterPanel` only invokes a callback; there is no rendered UI or controller. The service integration test calls the service directly, so it does not demonstrate selection changes, reset behavior, accessible controls, or user-visible results. | Specify the UI host and interaction contract before integration. Test selection, change and clearing against the original results, plus accessible labels, keyboard use and result/error announcements in the selected UI stack. |
| DR-05 | Major | The diagram allows external acquisition, but does not state how overlapping requests interact with changed search criteria or how malformed records are handled. An older response could overwrite newer results, and incomplete records could be displayed or silently excluded. | If asynchronous acquisition is introduced, prevent stale responses from replacing current results and surface errors. Agree a record-validation policy with the data owner before implementing an adapter. |
| DR-06 | Minor | The migrated Python tests cover property-type OR, exact non-substring matching and filtered-order preservation; integration tests cover the service and callback. Controller/data-boundary behavior is not yet implemented or covered. | Add focused tests for remaining cases when those behaviors are implemented or changed. |
| DR-07 | Recommendation | The Python migration uses `str.lower()` in place of JavaScript `toLocaleLowerCase()`. Locale-sensitive matching may differ; Jira does not specify a locale or localization policy. | Confirm the target locale and comparison contract before changing normalization; test representative values once that policy is agreed. |

## Design decisions and status

**Existing repository conventions, already documented:** keep business filtering in pure utilities, keep external access behind services, use exact case-insensitive matching, combine amenities with AND and property types with OR, combine groups with AND, and preserve result order when no sort is requested.

**Proposed review dispositions, not stakeholder-approved:** validate data at the external/orchestration boundary, distinguish errors from empty results, guard asynchronous results against stale responses, and require a complete local result set or an agreed source-side filtering approach. These are reflected in [architecture.md](./architecture.md) as recommendations.

**Awaiting agreement:** actual source and schema, pagination and completeness, supported options and invalid-input policy, UI host and interactions, accessibility standard, and locale policy. No stakeholder approval has been recorded in this review.

## Review checklist

- [x] Requirements and existing filtering boundaries reviewed against the design.
- [x] Component responsibilities and intended verification traced.
- [ ] Result completeness, data contract, and invalid-input behavior agreed.
- [ ] Rendered UI, accessibility, and integration behavior verified.
- [ ] Performance validated using representative result sets.
- [ ] Security of the eventual external integration and rendering verified.

## Stage 3 — approved architecture and selected Free Wi-Fi/Hotel whitespace case

**Scope reviewed:** The approved architecture and requirements for the `Free Wi-Fi` amenity, `Hotel`
property type, combined AND behavior, and the selected mixed-case/surrounding-whitespace record
and criteria scenario. The existing pure utility and unit/integration sources listed above were
rechecked. No source, test, checkpoint, or external file was changed; no tests were run.

| ID | Severity | Evidence and impact | Disposition |
|---|---|---|---|
| DR-S3-01 | Major | `src/utils/filter_utils.py` trims and lowercases string values, so the selected implementation path appears capable of matching `"  FREE WI-FI  "` to `" Free Wi-Fi "` and `"  HOTEL "` to `" Hotel "`. However, `tests/unit/test_filter_utils.py` verifies case-insensitive matching without whitespace and does not cover whitespace in both criteria and record fields for a hotel that also fails the amenity or property-type side. The behavior required for the selected workflow is therefore not directly evidenced. | Add only a focused unit test, when implementation work resumes, for mixed case and surrounding whitespace in both filter criteria and record fields, retaining a positive hotel/Free Wi-Fi match and a negative case for each active filter. No implementation change is required by this review. |

**Existing unresolved risks (not resolved by this stage):** Complete/paginated result scope,
the actual record and source contracts, malformed-record and invalid-criteria policy, supported
option values, UI/accessibility integration, asynchronous stale responses, and locale-sensitive
case behavior remain open as recorded by DR-01 through DR-07. In particular, DR-02 and DR-03
describe risks that the selected whitespace case does not establish or change.

**What remains unverified:** Direct execution of the selected scenario, stakeholder agreement on
whitespace handling because Jira does not specify it, the rendered UI and callback integration,
complete result retrieval, and any external data contract or accessibility requirement.
