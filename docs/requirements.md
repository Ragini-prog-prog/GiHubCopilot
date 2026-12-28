# Requirements

## Source

- **Jira:** [EPMCDMETST-84196](https://jiraeu.epam.com/browse/EPMCDMETST-84196)
- **Issue type:** Epic
- **Status:** Open
- **Summary:** Enable travelers to efficiently find preferred accommodations by filtering search results based on amenities and property types.

## User story

As a traveler,  
I want to filter accommodation search results by amenities (**Free Wi-Fi**) and property type (**Hotel**),  
so that I can quickly find properties matching my preferences.

## Confirmed scope

The Jira description identifies these filter values:

- Amenity: `Free Wi-Fi`
- Property type: `Hotel`

No other filter values or changes to search data sources are specified by the issue.

## Acceptance criteria

The issue does not include detailed acceptance criteria. The following criteria make its stated behavior testable; combined-filter behavior also follows the repository's accommodation-filtering convention.

1. **Amenity filter:** Given accommodation search results, when `Free Wi-Fi` is active, the results include only accommodations matching that amenity.
2. **Property-type filter:** Given accommodation search results, when `Hotel` is active, the results include only accommodations matching that property type.
3. **Combined filters:** Given both filters are active, the results include only accommodations matching both `Free Wi-Fi` and `Hotel`.

### User-selected regression scenario

Given a hotel with Free Wi-Fi, when both filter values or record values have surrounding whitespace and different letter casing, the hotel still matches both filters. This scenario was selected for the current test workflow; Jira does not explicitly specify whitespace handling.

## Repository conventions

These are implementation constraints from the repository's custom instructions and Accommodation Filtering skill, not additional Jira details:

- Match filter criteria using exact, case-insensitive string comparison.
- Multiple selected amenities use AND semantics.
- Multiple selected property types use OR semantics.
- Combine amenity and property-type filter groups with AND semantics.
- Preserve result order when no sorting is requested; keep filtering independent of presentation concerns.

## Assumptions and open questions

- The Jira issue does not specify the accommodation data shape or API contract. Confirm those from the existing code and service boundaries during design.
- The issue does not specify filter-control interactions, persistence, loading/error behavior, empty-state copy, or accessibility standard.
- Only `Free Wi-Fi` and `Hotel` are confirmed values for this epic; support for additional options is not established by this issue.

## Traceability

| Criterion | Verification intent |
|---|---|
| Amenity filter | Unit test: matching `Free Wi-Fi` results are retained and non-matching results are excluded. |
| Property-type filter | Unit test: matching `Hotel` results are retained and non-matching results are excluded. |
| Combined filters | Unit or integration test: results satisfy both selected criteria. |
| Repository matching and combination conventions | Unit tests: case-insensitive exact matching, amenity AND, property-type OR, and cross-group AND. |
