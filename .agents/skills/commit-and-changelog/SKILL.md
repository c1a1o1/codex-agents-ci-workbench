---
name: commit-and-changelog
description: Draft clean conventional commit messages and grouped release changelog entries from the active git diff.
---

# Commit & Changelog

1. Run `git status` and `git diff --staged` (or `git diff`).
2. Group changes under `feat`, `fix`, `refactor`, `test`, `docs`, or `chore`.
3. Keep commit subject imperative and under 72 characters; list concrete verification in the body when meaningful.
4. Exclude sensitive paths, credentials, and unrelated formatting churn.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)*
