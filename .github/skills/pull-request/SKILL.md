---
name: pull-request
description: Prepare a traceable pull request, changelog, and reviewer checklist from verified changes and test evidence.
---

# Pull Request

1. Inspect the requested target repository, current branch, base branch, actual diff, requirements, review findings, and verification evidence.
2. Update the changelog and PR description with a summary, file-by-file changes and reasons, actual test evidence, limitations, and an unchecked reviewer checklist.
3. Distinguish a proposed workspace inventory from a verified Git diff. Do not invent changed-file classifications, approvals, test results, or completed capabilities.
4. Exclude credentials, environment files, generated environments, and unrelated changes. Verify the commit scope before committing.
5. If requested, create a source branch and commit, including the required co-author trailer, then create the PR using the confirmed base branch. Preserve any outstanding approval gates; use a draft when the work is incomplete.
6. If the repository, base branch, permissions, or actual changes cannot be verified, report the blocker instead of claiming a PR was created. Do not initialize a remote or write directly to its base branch without explicit authorization.
