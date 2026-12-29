# AGENTS.md

## Repo Orientation
- Keep changes minimal and strictly scoped to the requested issue or PR.
- Inspect existing modules and tests before introducing new helpers or dependencies.
- Never commit secrets, `.env` files, or generated build artifacts.

## Commands
- Validate this pack: `python3 scripts/validate.py`
- Inspect diff before finalizing: `git diff --stat`

## Coding & Verification Rules
1. Reproduce bugs with a targeted check before editing source files.
2. Wrap multi-step billing, credit, or entitlement updates in database transactions.
3. Verify external API or CLI outputs strictly; report exact exit codes.
4. Keep specialized playbooks in `.agents/skills/*/SKILL.md` instead of bloating `AGENTS.md`.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)*
