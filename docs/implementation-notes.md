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

## Stage 5 — SC-01 clear Free Wi-Fi, retain Hotel

- Corrected only the approval/status wording in `docs/requirements.md` to match its approved revision. Requirement semantics, acceptance criteria, and scope were not changed.
- Added exactly two automated cases: `test_clear_free_wifi_retains_hotel_and_original_order` in the unit suite and `test_callback_clear_free_wifi_retains_hotel_and_original_order` in the integration suite. Both use the approved five-record fixture; assert exact IDs before and after clearing Free Wi-Fi; preserve Hotel, ordering, and non-hotel exclusion; and compare the original data against a deep copy. Integration additionally asserts both complete forwarded criteria maps and that each callback uses the original list object.
- Added one SC-01 manual case to `docs/manual-test-cases.md`, with the approved concrete data, prerequisites/imports, Python steps and expected results. Its status is **Not Run**; it was not manually executed. Playwright tests/configuration are recorded **Not Found / not applicable**.
- Activation attempt `. .\.venv\Scripts\Activate.ps1` was blocked because PowerShell script execution is disabled. Switched to the project environment using `.venv\Scripts\activate.bat` in `cmd.exe`. With `PYTHONDONTWRITEBYTECODE=1`, the actual combined command was:
  `& $env:ComSpec /c 'call .venv\Scripts\activate.bat && set PYTHONDONTWRITEBYTECODE=1 && python -c "import sys; print(sys.executable)" && python -m unittest tests.unit.test_filter_utils.FilterAccommodationsTests.test_clear_free_wifi_retains_hotel_and_original_order tests.integration.test_accommodation_search.AccommodationSearchTests.test_callback_clear_free_wifi_retains_hotel_and_original_order -v && python -m unittest discover -s tests -v'`
- Actual environment output: `c:\TestingAutomationFrameworks\CapstoneCopilot\.venv\Scripts\python.exe`.
- Focused result: `Ran 2 tests in 0.001s`, `OK`. Full unchanged regression suite plus the two new cases: `Ran 18 tests in 0.002s`, `OK`.
- No production code was modified. No existing automated tests were edited; test change count is exactly two. Checkpoint was read-only and not modified.
- Implementation work is complete and **human-approved** in the checkpoint. Code review follows below; verification-stage and PR work remain gated. The PowerShell activation policy limitation is resolved for these test runs by `activate.bat`.

## Stage 6 — SC-01 peer review

The Code Reviewer inspected the actual scenario diff, requirements, tests, manual case, and dependency configuration. Tests were not rerun during review; implementation evidence is focused 2/2 and full-suite 18/18.

| Area | Result and evidence |
|---|---|
| Correctness | Pass: both tests assert initial combined results and restored ordered Hotel-only results. Integration checks forwarded criteria and original-list reapplication. |
| Security / input | Pass for this diff: no secrets, credential-bearing inputs, or validation changes added. |
| Error handling | Existing behavior preserved: regression tests cover invalid/empty data and missing fields; API/file I/O is not applicable to this in-memory scenario. |
| Coverage | Pass: exactly one unit and one integration case added, existing tests unchanged; manual case documented as Not Run. |
| Clarity | Pass: names, concrete data, before/after results, and manual steps describe SC-01. |
| DRY | Pass: small independent test fixtures do not warrant a production abstraction. |
| Dependency safety | Unverified formal audit: no dependency changes/additions, and `package.json` has no dependencies. No vulnerability-free claim is made. |

Finding CR-01 (Low): stale implementation-approval wording in this document and `docs/impl-plan.md` conflicted with the checkpoint. The orchestrator corrected status wording only; no scope or runtime changes were required.

No blocking code finding was identified. Code review is human-approved in `checkpoint.json`. Manual execution remains Not Run; Playwright tests/configuration are Not Found / not applicable. Current verification evidence is in `docs/verification-report.md`; later actions remain gated.
