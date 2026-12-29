# AGENTS.md (packages/api)

Inherits root repository guidelines. Overrides for `packages/api`:

- Test command: `pytest packages/api/tests -q`
- Lint command: `ruff check packages/api`
- Contract rule: All public response fields must remain backward compatible or bump `/v2`.
- Database rule: Never add destructive schema drops inside the same release as code cutover.
