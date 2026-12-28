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

## Stage 5 — selected normalization regression

- Added one unit test for mixed case and surrounding whitespace in both Free Wi-Fi/Hotel criteria and record fields. It checks a match and independent amenity and property-type nonmatches; production code is unchanged.
- With `PYTHONDONTWRITEBYTECODE=1`, `.\.venv\Scripts\python.exe -m unittest tests.unit.test_filter_utils.FilterAccommodationsTests.test_combined_filters_normalize_case_and_surrounding_whitespace -v` passed: `Ran 1 test in 0.000s`, `OK`.
- With the same environment setting, `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` passed: `Ran 16 tests in 0.001s`, `OK`.
- The existing source, UI, data-contract, invalid-input, supported-option, and locale decisions remain open; this regression does not resolve them.
