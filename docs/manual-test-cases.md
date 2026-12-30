# Manual test cases

## SC-01 — Clear Free Wi-Fi while retaining Hotel

| Field | Details |
|---|---|
| Requirement / acceptance references | SC-01; FR-01–FR-04; FR-06; AC-01–AC-03; V-02 |
| Status | **Not Run** |
| Prerequisites | Run from the repository root with the project `.venv` activated. Python standard library and the existing `FilterPanel` and `search_accommodations` modules are used; no server, rendered UI, or external service is required. |

### Ordered test data

```python
accommodations = [
    {"id": "hotel-no-wifi-1", "propertyType": "Hotel", "amenities": ["Pool"]},
    {"id": "hotel-wifi-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
    {"id": "apartment-wifi", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
    {"id": "hotel-no-wifi-2", "propertyType": "Hotel", "amenities": []},
    {"id": "hotel-wifi-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
]
```

### Python steps and expected results

1. Start Python at the repository root and run the following steps. The deep copy is the pre-test snapshot; the callback records each complete criteria map and applies it to the original list.

   ```python
   from copy import deepcopy

   from src.components.filter_panel import FilterPanel
   from src.services.accommodation_service import search_accommodations

   accommodations = [
       {"id": "hotel-no-wifi-1", "propertyType": "Hotel", "amenities": ["Pool"]},
       {"id": "hotel-wifi-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
       {"id": "apartment-wifi", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
       {"id": "hotel-no-wifi-2", "propertyType": "Hotel", "amenities": []},
       {"id": "hotel-wifi-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
   ]
   original_snapshot = deepcopy(accommodations)
   results = []
   forwarded_criteria = []

   def search_with_criteria(criteria):
       forwarded_criteria.append(deepcopy(criteria))
       results.append(search_accommodations(accommodations, criteria))

   panel = FilterPanel(on_change=search_with_criteria)
   ```

2. Apply both criteria:

   ```python
   panel.handle_change(
       {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}
   )
   [item["id"] for item in results[-1]]
   ```

   Expected IDs: `["hotel-wifi-1", "hotel-wifi-2"]`.

3. Clear only Free Wi-Fi, retaining Hotel. Reapply to `accommodations`, not to `results[-1]`:

   ```python
   panel.handle_change({"amenities": [], "propertyTypes": ["Hotel"]})
   [item["id"] for item in results[-1]]
   ```

   Expected IDs: `["hotel-no-wifi-1", "hotel-wifi-1", "hotel-no-wifi-2", "hotel-wifi-2"]`. The relative order from the source list is preserved, and `apartment-wifi` is excluded.

4. Check forwarded criteria and that filtering did not mutate the original or nested records:

   ```python
   forwarded_criteria
   accommodations == original_snapshot
   ```

   Expected criteria maps, in order:
   `[{"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}, {"amenities": [], "propertyTypes": ["Hotel"]}]`.
   The nonmutation comparison should be `True`.

### Browser-test availability

Playwright tests/configuration: **Not Found / not applicable** in the repository. This Python-only case has no browser or UI steps.
