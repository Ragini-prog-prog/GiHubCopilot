---
name: implementation-planning
description: Build prioritized, dependency-ordered implementation plans from requirements, architecture, and design-review findings.
---

# Implementation Planning

Use this skill when planning implementation of a reviewed architecture.

1. Read `docs/requirements.md`, `docs/architecture.md`, `docs/design-review.md`, the existing plan, and relevant code and tests.
2. Identify existing functionality, missing work, and unresolved review findings without inventing requirements or contracts.
3. Update `docs/impl-plan.md` with prioritized tasks, explicit prerequisite IDs, expected outcomes, and verification.
4. Identify tasks ready to start, tasks blocked on other tasks, and external decisions or approvals. List conditional paths without assuming they will be needed.
5. Preserve repository conventions and existing behavior. Include targeted unit and integration testing for behavior changes and separate unverified future work from completed work.
6. Do not change production code or claim stakeholder approval or test results without evidence.
