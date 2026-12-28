---
name: code-review
description: Review implementation and tests against requirements, reporting evidence-backed findings before a pull request.
---

# Code Review

1. Read the requirements, relevant design decisions, implementation, tests, and dependency manifests.
2. Examine correctness, input validation, error handling, secret handling, test coverage, clarity, duplication, and dependency safety. Include missing-field and not-found cases where applicable.
3. Use targeted, non-destructive tests or minimal reproductions to verify suspected behavior. Never print or transmit credentials.
4. Report actionable findings in severity order with file and line references, impact, and recommended fixes. Distinguish existing risks, confirmed issues, and unresolved design choices.
5. State what was tested and what could not be verified. Do not claim a dependency is safe without an appropriate audit or invent vulnerabilities.
6. Do not modify production code or create a pull request during the review.
