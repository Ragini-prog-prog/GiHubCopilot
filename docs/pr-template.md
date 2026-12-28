# Pull request description

Use this template when preparing a pull request. Replace the prompts below with information verified against the actual source and base branches; do not describe changes already on the base branch as part of the PR.

## Summary

<!-- Explain what this PR changes and why in 2-3 sentences. Link the relevant issue when applicable. -->

## Changes Made

<!-- List each added, modified, or deleted file and its reason, based on the actual Git diff. Do not include secrets or ignored local files. -->

## Test Evidence

<!-- Include exact commands and observed output, or links to relevant CI results. For documentation-only changes, state what was checked. -->

## Known Limitations

<!-- List open review findings, unverified behavior, and out-of-scope work. Do not claim approval or completion that has not been verified. -->

## Reviewer Checklist

- [ ] Confirm the base branch, source branch, and file-by-file diff.
- [ ] Review the change against its requirements and open design decisions.
- [ ] Check the test evidence and remaining verification gaps.
- [ ] Review security, accessibility, and dependency risks where applicable.
- [ ] Confirm no credentials or unintended files are included.
- [ ] Review the changelog and remaining limitations before approval.
