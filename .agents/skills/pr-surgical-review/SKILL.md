---
name: pr-surgical-review
description: Perform a severity-ranked diff review focused on correctness, security boundaries, and transaction safety.
---

# PR Surgical Review

1. Scope review to `git diff origin/main...HEAD`.
2. Flag High/Medium/Low issues across: auth checks, unescaped output, missing DB transactions, unverified webhook payloads, and silent exception swallowing.
3. For each finding cite file, line, failure mode, and smallest viable patch.
4. Confirm tests cover both the happy path and the key failure path.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)*
