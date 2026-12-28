# Implementation notes

## Current scaffold

- Migrated filtering to the pure Python utility `src/utils/filter_utils.py` and its wrapper to `src/services/accommodation_service.py`.
- Migrated the callback-only panel to `src/components/filter_panel.py` and public exports to `src/__init__.py`.
- Migrated the existing JavaScript unit and service integration tests to Python `unittest`; added migration checks for exact matching, property-type OR, and invalid inputs.
- Kept the Jira MCP launcher in Node.js. There is no rendered UI, external accommodation data source, or search controller.

## Compatibility and open issues

- Python APIs use snake_case; accommodation and criteria keys remain `propertyType` and `propertyTypes`.
- Filtering still uses amenity AND, property-type OR, and cross-group AND, preserving input order.
- Non-list result sets still return an empty list; explicit `None` criteria raise an error. Boundary validation and unsupported option handling remain open as described in the design review.
- Python `str.lower()` is not locale-aware and may differ from the former JavaScript `toLocaleLowerCase()` in some locales. A locale policy is still outstanding.
- Python Playwright tests are deferred until a real UI exists. The original implementation-plan blockers remain open.
