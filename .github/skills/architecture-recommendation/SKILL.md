---
name: architecture-recommendation
description: Recommend and document a traceable architecture based on requirements and existing project code.
---

# Architecture Recommendation

Use this skill when proposing or updating the architecture for a feature.

## Workflow

1. Read `docs/requirements.md` and inspect relevant source files, tests, dependencies, and `docs/architecture.md`.
2. Identify existing components and gaps before proposing changes.
3. Document component responsibilities and boundaries, a component diagram, data flow, technology choices, and their rationale in `docs/architecture.md`.
4. Trace the design to requirements and distinguish implemented behavior from proposed behavior.
5. Record alternatives, tradeoffs, security and accessibility concerns, assumptions, and open decisions without inventing API contracts or requirements.
6. Preserve existing behavior and keep data access behind services and business filtering in pure utilities, not UI components.
