# Requirements — finalized draft awaiting human approval

## Source and provenance

- **Jira issue:** [EPMCDMETST-84196](https://jiraeu.epam.com/browse/EPMCDMETST-84196)
- **Issue type:** Epic
- **Status:** Open
- **Summary:** Enable travelers to efficiently find preferred accommodations by filtering search results based on amenities and property types.
- **User story:** As a traveler, I want to filter accommodation search results by amenities (Free Wi-Fi) and property type (Hotel), so that I can quickly find properties matching my preferences.
- **Source verification:** Directly verified by the orchestrator with `jira_get_issue`; the issue, link, type, status, summary, and story above are confirmed source facts. This requirements stage made no separate Jira retrieval.
- **Artifact status:** Finalized draft; awaiting explicit human requirements approval. It is not approved.

## Requirements and provenance

### Source-stated requirements

| ID | Requirement | Basis |
|---|---|---|
| FR-01 | A traveler can filter accommodation search results by the Free Wi-Fi amenity. | Jira story |
| FR-02 | A traveler can filter accommodation search results by the Hotel property type. | Jira story |

### Human-confirmed requirements

| ID | Requirement | Basis |
|---|---|---|
| FR-03 | The traveler can apply the amenity and property-type filters together. | Human-selected full-story scope; combined semantics confirmed during clarification |
| FR-04 | Clearing a filter may be performed independently: clearing an amenity leaves active property-type criteria unchanged, and clearing a property type leaves active amenity criteria unchanged. | Human clarification |
| FR-05 | Clearing all active filters restores the original, unfiltered accommodation results in their original order. | Human clarification |
| FR-06 | Filtering behavior is provided within the existing Python utilities/services/callback scaffold; no rendered UI or external integration is in scope. | Human clarification |
| FR-07 | When no accommodation matches the active criteria, return an empty list. | Human clarification |
| FR-08 | Preserve existing invalid/missing-data behavior and report resulting gaps during review. Nonempty unmatched string filter values remain active criteria; they are not silently ignored. | Human clarification; existing scaffold behavior |

### Repository-constrained requirements

| ID | Requirement | Basis |
|---|---|---|
| NFR-01 | Match strings exactly after surrounding-whitespace trimming and case-insensitive normalization. Do not implement substring or locale-sensitive matching. | Existing repository behavior |
| NFR-02 | Apply AND semantics within the selected amenity set, OR semantics across selected property types, and AND semantics across the amenity and property-type groups. | Existing filtering convention and human-confirmed matching decision |
| NFR-03 | Preserve input order for retained results. No sorting is requested or introduced. | Human-confirmed matching decision and existing behavior |
| NFR-04 | Filtering must be pure with respect to its input: applying filters must not mutate the accommodation records or result input. | Human-confirmed non-functional constraint and existing test |
| NFR-05 | Preserve existing input validation, including existing handling of invalid result sets and `None` criteria. | Human-confirmed invalid-data decision and existing code |
| NFR-06 | Do not add new quantitative performance or availability targets. | Human clarification |
| NFR-07 | Do not expose secrets in output or commits. | Human clarification and repository rules |
| NFR-08 | UI accessibility requirements are not applicable because no UI is in scope. | Human clarification |

## Acceptance criteria

| ID | Traced requirement | Acceptance criterion | Suggested verification |
|---|---|---|---|
| AC-01 | FR-01, NFR-01 | An active `Free Wi-Fi` criterion retains records that have an amenity equal to it after whitespace normalization and case-insensitive comparison, and excludes records that do not. | Unit test using matching, nonmatching, mixed-case, and whitespace records |
| AC-02 | FR-02, NFR-01 | An active `Hotel` criterion retains records whose property type equals `Hotel` after normalization and excludes records with another property type. | Unit test using matching and nonmatching property types |
| AC-03 | FR-03, NFR-02 | When Free Wi-Fi and Hotel are both active, only records that match the amenity and the property type are retained. | Unit and callback/service integration test |
| AC-04 | FR-04 | Clearing one active filter leaves the other active filter applied; clearing each filter category independently produces the corresponding filtered result set. | Unit/integration test for criteria reapplication |
| AC-05 | FR-05 | Clearing all filters reapplies no criteria and returns the original records in their original order. | Unit/integration test for clear-all behavior |
| AC-06 | FR-07 | No matching records produce an empty list, including when the input is empty or active criteria have no match. | Unit test |
| AC-07 | FR-08, NFR-05 | Existing invalid/missing-data behavior remains unchanged: missing fields do not satisfy active criteria, invalid result shapes follow existing behavior, and no unsupported or unmatched nonempty filter string is silently ignored. | Unit test and review |
| AC-08 | NFR-02 | Multiple amenities require all selected values; multiple property types accept any selected value; the two groups are combined with AND. | Unit test for amenity AND, property-type OR, and cross-group AND |
| AC-09 | NFR-01, NFR-02 | Matching remains exact, case-insensitive, and whitespace-normalized; it does not rely on substring matching. | Unit test for exact and negative substring cases |
| AC-10 | NFR-03 | Filtered output preserves the relative order of matching records from the input. | Unit test using multiple ordered matches |
| AC-11 | NFR-04 | Applying any filter leaves the original accommodation list and record values unchanged. | Unit test comparing input before and after filtering |
| AC-12 | FR-06 | The callback/service scaffold can carry and reapply criteria without requiring a rendered UI or external integration. | Existing callback/service integration tests; no UI or external-service test |
| AC-13 | NFR-07 | Outputs and committed files contain no secrets. | Code review and final commit-scope inspection without printing credentials |

## Scope and exclusions

### In scope

- Free Wi-Fi amenity filtering.
- Hotel property-type filtering.
- Combined Free Wi-Fi and Hotel filtering.
- Independent filter clearing and clear-all restoration.
- Existing Python utility, service, and callback scaffold only.
- Preservation of existing exact, normalized, combined, stable-order, nonmutating behavior.
- Existing invalid/missing-data behavior and review reporting of gaps.

### Exclusions

- Rendered UI or UI interaction implementation.
- External accommodation search systems or live data integration.
- Production API, persistence, pagination, sorting, or new service contracts.
- New amenity or property-type values beyond focus on Free Wi-Fi and Hotel, while preserving other existing values.
- New quantitative performance, capacity, availability, security, or UI accessibility targets.
- Work on architecture, design, implementation, verification reports, or pull-request content in this stage.
- Test execution or test results not yet established in this stage.

## Existing evidence and limitations

- `src/utils/filter_utils.py` implements normalization, exact matching, amenity AND/property OR/cross-group AND behavior, stable result insertion order, and nonmutating output construction.
- `tests/unit/test_filter_utils.py` records unit coverage for Free Wi-Fi, Hotel, combined filters, normalization, exact matching, missing fields, no matches, invalid data, stable order, and input nonmutation.
- `tests/integration/test_accommodation_search.py` records callback/service coverage for combined filtering and reapplying changed or cleared criteria.
- These are repository evidence; this requirements stage has not executed tests or claimed passing verification.
- Existing behavior treats nonempty unmatched string criteria as active, nonmatching criteria. This follows the human-confirmed resolution rather than the accommodation-filtering skill's unsupported-option rule.
- Human-confirmed scope is the Python scaffold: no UI, external integration, or new interface contract is assumed.

## Assumptions

- Free Wi-Fi and Hotel remain existing supported option values and preserve existing handling of other values.
- The original, unfiltered result set is the source list supplied before filtering; clear-all means no active criteria, not recreating or fetching data.
- Existing test scaffolds remain the verification context unless a later stage changes scope with approval.
- No new quantitative performance/availability targets or UI accessibility requirements apply. The confirmed input-validation and secret-exclusion constraints still apply.

## Open questions

- None identified for the finalized requirement draft. Any new ambiguity discovered during implementation or verification should be recorded and require human clarification rather than assumption.

## Approval status

**Finalized requirements draft — awaiting explicit human requirements approval.**

This document is not approved, and no commit, push, pull request, test execution, checkpoint edit, or subsequent-stage delegation is authorized by requirements capture.
