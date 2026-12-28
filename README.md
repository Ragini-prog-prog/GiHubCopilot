# Accommodation Search & Filtering

Framework-neutral Python scaffold for filtering accommodation search results by amenities and property types. Node.js is retained for the Jira MCP launcher.

## Initial Feature

The initial story covers:

- Filtering by `Free Wi-Fi`
- Filtering by property type `Hotel`
- Combining both filters
- Preserving unfiltered result order

## Project Structure

- `.github/` - repository instructions, prompts, agents, skills, and hooks
- `src/` - application components, services, utilities, and exports
- `tests/` - unit and integration tests
- `docs/` - Agentic SDLC documentation

## Getting Started

Create and activate a Python virtual environment, then run:

```powershell
python -m unittest discover -s tests -v
```

The tests use Python's standard library. Playwright UI tests are deferred because this scaffold has no rendered UI.

## SDLC Documents

Implementation follows the documents in `docs/` from requirements through pull-request preparation.
