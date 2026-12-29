---
name: gh-fix-ci
description: Inspect failing GitHub Actions checks, reproduce the failure locally, apply a minimal patch, and verify green.
---

# Fix Failing CI

1. List failing runs: `gh pr checks` or `gh run list --limit 5`.
2. Download only failing logs: `gh run view <run-id> --log-failed`.
3. Reproduce the exact failing command locally (match env vars, Python/Node version, flags).
4. Fix the underlying bug with the smallest diff; do not silence lint rules or skip failing tests.
5. Re-run the exact CI command locally and confirm exit code `0` before pushing.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)*
