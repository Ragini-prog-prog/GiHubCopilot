---
name: design-review
description: Review an architecture against requirements and existing code before implementation.
---

# Design Review

Use this skill for a structured design review of an accommodation filtering change.

1. Read `docs/requirements.md`, `docs/architecture.md`, the existing review, and relevant source and tests.
2. Examine requirement coverage, component boundaries, correctness, data contracts, error handling, accessibility, security, performance, and testability.
3. Record evidence-backed findings in `docs/design-review.md` as blocker, major, minor, or recommendation, with impact and a concrete disposition.
4. Update `docs/architecture.md` to clarify the recommended design when needed. Separate existing behavior and agreed conventions from proposed safeguards and unresolved product or technical decisions.
5. Record what was reviewed and what remains unverified. Do not claim stakeholder agreement, completed tests, or implemented behavior without evidence.
6. Do not change production code during the review.
