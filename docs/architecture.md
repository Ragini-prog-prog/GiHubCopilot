# Architecture recommendation

## Scope and status

This recommendation addresses [EPMCDMETST-84196](https://jiraeu.epam.com/browse/EPMCDMETST-84196), as captured in [requirements.md](./requirements.md): filter accommodation search results by `Free Wi-Fi`, `Hotel`, and both together. Jira does not specify a UI framework, external API, or data source. This document proposes boundaries without defining those missing contracts.

The current scaffold already has a callback-only `FilterPanel`, a service that filters a supplied array, a pure filter utility, and module exports. It does **not** contain a rendered UI, a search orchestration component, or an external data source. The UI, orchestration, and any data-access service below are recommendations, not completed features.

## Component diagram

```mermaid
flowchart LR
    Traveler[Traveler] --> UI[Filter controls and results UI<br/>proposed]
    UI -->|criteria changes| Controller[Search controller<br/>proposed]
    Controller -->|request search results| DataService[Accommodation data service<br/>proposed, if needed]
    DataService -->|retrieve records| Source[External data source<br/>not specified]
    DataService -->|records or error| Controller
    Controller -->|records and criteria| SearchService[search_accommodations<br/>existing]
    SearchService -->|delegate| Filter[filter_accommodations<br/>existing pure utility]
    Filter -->|filtered records| SearchService
    SearchService -->|filtered records| Controller
    Controller -->|view state| UI
```

The diagram shows the proposed acquisition path only if an external data source is needed. The current service accepts an array supplied by its caller; it does not fetch records.

## Components and responsibilities

| Component | Status | Responsibility |
|---|---|---|
| Filter controls and results UI | Proposed; `FilterPanel` currently only forwards criteria via a callback | Present filter choices and results, capture selections, and render state supplied by the controller. No fetching or business filtering. |
| Search controller | Proposed | Coordinate the current result set and criteria, call the filtering service when either changes, and provide view state to the UI. Keep filtering and fetching outside components. |
| Accommodation data service | Proposed only if external access is needed | Retrieve accommodation records and surface errors through a contract agreed with the actual data source. No source or API is assumed. |
| `search_accommodations` | Existing: `src/services/accommodation_service.py` | Accept an accommodation list and criteria and delegate to the filter utility. It currently does not fetch data. |
| `filter_accommodations` | Existing: `src/utils/filter_utils.py` | Purely filter supplied records by normalized criteria, retaining input order. |
| `src/__init__.py` | Existing | Export the current scaffold's public Python modules. Extend exports only if needed by the eventual integration. |

## Data flow

1. A caller supplies the initial accommodation result set; if the real system fetches it externally, a data service obtains it and returns either records or an error to the controller.
2. The UI sends selected criteria to the controller. The existing callback-only `FilterPanel` is a possible entry point, not a complete UI.
3. Once the relevant result set is confirmed complete and valid, the controller passes the original result set and current criteria to `search_accommodations`, which delegates to `filter_accommodations`. Recompute from the original set when selections change, rather than filtering previously filtered results.
4. The utility returns matching records without mutating the input. The controller supplies the filtered result set and relevant state to the UI.
5. Render a successful empty result separately from data-access errors. Exact empty, loading, and error interactions and copy require product decisions.

The existing utility expects a list of records with an `amenities` list and `propertyType` string, and criteria with `amenities` and `propertyTypes` lists. These are **local scaffold shapes**, not a confirmed external API contract. Its current normalization trims strings and uses Python's Unicode lowercase operation; valid criteria use exact normalized matching. This is not locale-aware and may differ from the former JavaScript implementation in some locales. Multiple amenities use AND, property types use OR, and the two groups use AND. Empty criteria leave the result set unfiltered.

For the user-selected Free Wi-Fi/Hotel regression scenario, retain this existing normalization in the pure utility; no new component or production behavior is proposed. Add focused unit coverage for case and surrounding whitespace in criteria and record fields, including records that fail one of the two active filters. Jira does not explicitly require whitespace handling.

## Technology choices and alternatives

- **Python modules:** use framework-neutral application modules and avoid adding a framework before the UI host is known. The Jira MCP launcher remains a separate Node.js ES module.
- **Pure in-memory filtering:** retain the existing utility for a complete relevant result set. It is straightforward to test and does not require network calls when criteria change. Confirm completeness with the data owner before relying on local filtering: one page may omit matches. For incomplete or large datasets, agree a source-side filtering contract and measure real workloads before selecting an approach.
- **Service boundary for external access:** add an adapter only when a real data source is identified. Do not have UI components perform network requests.
- **Python `unittest`:** use the standard library for unit and service integration tests. Add Python Playwright UI tests once a real UI exists.

## Requirement traceability and verification

| Requirement | Architectural support | Verification intent |
|---|---|---|
| `Free Wi-Fi` filter | Controller supplies amenity criteria to the pure utility. | Unit test matching and non-matching records. |
| `Hotel` filter | Controller supplies property-type criteria to the pure utility. | Unit test matching and non-matching records. |
| Both filters | Utility combines amenity and property-type groups with AND. | Unit and workflow integration tests for matching both. |
| Selected whitespace and case regression | Existing normalization applies to criteria and record fields before exact matching. | Unit test for combined Free Wi-Fi/Hotel matching, including nonmatches. |
| Repository matching and combination conventions | Utility performs case-insensitive exact matching, amenity AND, and property-type OR. | Unit tests for casing and multiple selections; verify preserved input order. |
| Existing behavior | Filtering accepts empty criteria and reuses the supplied result set. | Unit and integration tests for no active filters. |

The Python tests cover the two individual filters, combination, case-insensitive matching, no active filters, exact matching, property-type OR, and some invalid input behavior, plus a service integration test. These tests are not evidence that a rendered UI or external integration works.

## Design-review safeguards

The following are recommendations from [design-review.md](./design-review.md), not implemented guarantees or stakeholder-approved contracts:

- Confirm whether acquisition returns the complete relevant result set before using in-memory filtering for the whole search. If it does not, agree filtering and pagination behavior with the data owner.
- Validate result and criteria shapes at the future orchestration/data boundary and explicitly surface invalid data or acquisition failures; do not treat them as successful empty results. The existing utility and service behavior remains unchanged until a separate, tested behavior change is approved.
- When asynchronous retrieval is introduced, ensure older responses cannot overwrite results for a newer search. Agree a policy for malformed individual records with the data owner.
- The Accommodation Filtering skill calls for ignoring unsupported option values, but the current utility does not check non-empty values against a supported set. Confirm the authoritative option set and desired invalid-value behavior before changing it; do not silently drop non-empty criteria without agreement.
- Define the UI integration and add end-to-end interaction and accessibility verification when a UI host is chosen. Add focused tests for exact matching, multiple property types, ordering, and boundary failures as those behaviors are implemented or changed.

## Security, accessibility, and reliability

- Treat external accommodation data as untrusted; render text safely and keep credentials out of UI code and source control. The eventual data service must enforce its own authentication and transport requirements.
- Use accessible labels and keyboard-operable controls, and communicate result changes and errors accessibly in the eventual UI. The required accessibility standard and exact interaction remain open.
- Surface data-access failures rather than presenting them as successful empty results. The existing utility returns an empty array for a non-array input; handling and validation at the future data boundary require an explicit design decision.
- Preserve result order and avoid hidden network requests when changing criteria. Test performance with representative data before choosing a larger-scale approach.

## Open decisions

- What is the actual data source, record contract, and owner of search-result retrieval?
- Which UI framework and controller integration are appropriate for the host application?
- What should filter controls, empty and error states, persistence, and accessibility conformance look like?
- Are additional amenity or property-type options required? The Jira issue confirms only `Free Wi-Fi` and `Hotel`.
- How large and paginated are result sets, and should filtering eventually happen at the data source?
- What supported option set and invalid-criteria and malformed-record policies should apply?
- Which locale and case-comparison behavior should be used across runtimes?
