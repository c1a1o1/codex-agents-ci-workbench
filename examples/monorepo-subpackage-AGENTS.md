# AGENTS.md (packages/api)

Inherits root repository guidelines. Overrides for `packages/api`:

- Test command: `pytest packages/api/tests -q`
- Lint command: `ruff check packages/api`
- Contract rule: All public response fields must remain backward compatible or bump `/v2`.
- Database rule: Never add destructive schema drops inside the same release as code cutover.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)*
