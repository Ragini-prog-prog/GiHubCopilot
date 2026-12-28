---
name: verification
description: Verify code and requested output documents against requirements with recorded evidence.
---

# Verification

1. Read the requirements, implementation, existing tests, and verification instructions.
2. Identify the requested output document and its quality criteria; ask if they are unclear. Never claim an unspecified document was checked.
3. Add focused tests for specified behavior where coverage is missing, then run relevant unit and integration suites. Do not invent expected behavior for unresolved contracts.
4. Review the identified document for accuracy, completeness, and consistency against its sources, plus any requested criteria.
5. Record exact commands, results, findings, and unverified areas in `docs/verification-report.md`. Do not expose credentials or claim verification that did not occur.
6. Leave production fixes and pull-request creation for a separately authorized task.
