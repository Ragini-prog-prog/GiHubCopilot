# Stage 2 — Architecture recommendation: SC-01

## Scope and status

This recommendation is limited to **SC-01** from the approved requirements revision recorded in `checkpoint.json` at commit `c9883950a4e34d1c8dfab63aa1567495d3def831`: start with Free Wi-Fi and Hotel applied, clear only Free Wi-Fi, retain Hotel, and restore every matching hotel—including hotels without Wi-Fi—in its original relative order.

The existing Python utility, service, and callback are sufficient. The recommendation is to preserve them and verify the scenario through them; it does not propose production-code changes, a new state manager, UI, controller, or external integration. Other filter-clearing combinations and clear-all are not new scenarios in this scope.

## Existing components and responsibilities

| Component | Existing responsibility |
|---|---|
| `src/utils/filter_utils.py` — `filter_accommodations` | Purely selects from a supplied list. It trims strings and normalizes with `str.lower()`, uses exact matches, applies AND across selected amenities, OR across property types, and AND between groups. It returns retained records in input order without modifying the input. Empty criteria groups are inactive. |
| `src/services/accommodation_service.py` — `search_accommodations` | Accepts supplied records and criteria and delegates to the utility. It does not fetch accommodation data. |
| `src/components/filter_panel.py` — `FilterPanel.handle_change` | Forwards a criteria map to its callback. It has no rendered UI or filtering/state-management logic. |
| Existing tests | Unit tests cover filter semantics and preservation behavior. Integration tests exercise the callback/service scaffold, combined filters, and changed/cleared criteria against original results. They do not currently cover this exact clear-Free-Wi-Fi/retain-Hotel case with a non-Wi-Fi hotel. |

## Recommended components and boundaries

Keep the existing solid-path components and their responsibilities unchanged. For this scenario, the caller invoking the callback supplies the complete current criteria and retains the original accommodation list for reapplication. The service remains the boundary for any future data access; none is needed or specified here. Business filtering remains exclusively in the pure utility.

```mermaid
flowchart LR
    Caller[Existing caller / callback host<br/>holds original list and current criteria]
    Panel[FilterPanel.handle_change<br/>existing callback]
    Service[search_accommodations<br/>existing service]
    Utility[filter_accommodations<br/>existing pure utility]

    Caller -->|criteria change| Panel
    Panel -->|complete criteria map| Service
    Caller -->|original supplied list| Service
    Service --> Utility
    Utility -->|new ordered result list| Service
    Service --> Caller
```

No controller, UI, data adapter, or external service is implied by the diagram. A future host or data source is outside SC-01 and requires a separately approved scope.

## SC-01 data flow

1. The caller starts with the original ordered accommodation list and criteria containing `amenities: ["Free Wi-Fi"]` and `propertyTypes: ["Hotel"]`.
2. The callback path supplies that complete criteria map to the existing service, which delegates to the utility. Both groups are active, so only matching hotels appear.
3. Clearing Free Wi-Fi removes only the amenity criterion; the current map retains `propertyTypes: ["Hotel"]`.
4. The caller reapplies that map to the **original list**, not to the previously filtered output. The utility returns every Hotel in the original relative order, including hotels without Wi-Fi; non-hotels remain excluded.
5. The utility returns a new list and leaves the original list and records unchanged.

This behavior reuses existing matching and ordering rules; it does not add sorting, fetching, or new filter semantics.

## Technology choices and rationale

- **Existing Python functions and service:** Already provide the required in-memory path without introducing a framework, dependency, or new contract.
- **Python standard-library `unittest`:** Existing unit and integration suites use it; the planned verification fits the repository's established approach.
- **Mermaid:** Documents the existing component path without implying infrastructure.

For implementation, plan exactly **two** new automated cases total: one unit case for the utility behavior and one callback/service integration case for the SC-01 transition. Both must verify the initial combined-filter result and the result after clearing only Free Wi-Fi, including ordered Wi-Fi and non-Wi-Fi hotels and exclusion of a non-hotel. The approved budget is two planned cases and no more than four total across unit and integration; existing regression tests remain unchanged and do not consume this budget. No tests are run as part of this architecture-only update.

During implementation, document SC-01 in `docs/manual-test-cases.md` with the requirements reference, prerequisites, concrete ordered Python data, numbered scaffold steps, expected results before and after clearing, and **Not Run** status until actually executed. Repository filename search found no Playwright tests or configuration; report **Not Found / not applicable** and do not invent UI steps or coverage.

## Requirements traceability

| Approved input | Architectural response |
|---|---|
| SC-01; FR-03 | Begin with Free Wi-Fi and Hotel together through the existing callback/service/utility path. |
| FR-04; NFR-02; NFR-03 | Remove only the amenity from the complete criteria map, retain Hotel, and reapply against original input. Existing utility semantics yield all matching hotels in stable order, including non-Wi-Fi hotels. |
| FR-06 | Use only the existing Python utility, service, and callback scaffold; no rendered UI or external integration. |
| FR-07, FR-08; NFR-01, NFR-04, NFR-05 | Preserve empty-result, unmatched/missing-data, exact normalized matching, nonmutation, and validation behavior; do not change unrelated filter semantics. |
| NFR-06, NFR-07, NFR-08; V-01, V-02 | Introduce no quantitative target or secret-bearing contract; UI accessibility is not applicable. Keep the two-case automated budget and implementation-stage manual-case requirements above. |

## Alternatives and trade-offs

- **Add a controller or state manager:** Not selected; the current caller/callback can submit the retained Hotel criterion and the original list, and no new state owner is required by SC-01.
- **Filter the previous output after clearing:** Not selected; this would permanently exclude hotels removed by the Wi-Fi filter. Reapplying to original input satisfies FR-04.
- **Add UI, browser testing, or external data access:** Deferred; none exists in the scaffold or is in scope. No API contract or infrastructure is inferred.

## Assumptions, risks, and open decisions

- **Assumption:** The caller can retain the original supplied result list and submit the complete current criteria after the change, as demonstrated by the existing callback/service test pattern.
- **Risk:** Reusing the prior filtered result as input would prevent non-Wi-Fi hotels from reappearing. Mitigation is the original-list data flow and SC-01 assertions for both Wi-Fi and non-Wi-Fi hotels in order.
- **Risk:** Changing the existing utility's validation or matching semantics could affect unrelated callers. Mitigation is to make no production change and retain the existing regression suite.
- **Open decisions:** None for SC-01's Python scaffold. Data-source completeness, any future UI/state mechanism, and associated accessibility requirements remain out of scope and require future approval.

## Security and accessibility

This scenario adds no data source, persistence, logging, credentials, or secret-bearing data. Preserve safe handling of records and criteria; do not expose secrets in documentation or output. There is no rendered interface, so UI accessibility is not applicable to this scope. Any future UI must be separately designed and reviewed for accessibility.

## Current verification status

The component and test inventory above records the Stage 2 baseline. SC-01 now has one added unit case and one added callback/service integration case; focused 2/2 and full-suite 18/18 passed in Stage 7. See [verification report](./verification-report.md) for actual commands and limitations. No production component was changed.
