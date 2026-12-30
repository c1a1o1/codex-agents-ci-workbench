# Codex AGENTS.md & CI Workbench

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-0f766e)](https://www.freecodexskills.top)

A **compositional OpenAI Codex CLI workbench** pairing layered `AGENTS.md` templates, a safe `workspace-write` `.codex/config.toml`, three modular `.agents/skills/` workflows, and a GitHub Actions PR-check template.

> Curated alongside the [Free Codex Skills Directory](https://www.freecodexskills.top) — discover verified `AGENTS.md` templates, Codex CLI skills, and CI automation packs.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Root `AGENTS.md` | [`AGENTS.md`](AGENTS.md) | Concise persistent instructions loaded automatically every Codex session |
| Monorepo Subpackage Template | [`examples/monorepo-subpackage-AGENTS.md`](examples/monorepo-subpackage-AGENTS.md) | Overrides build/test commands cleanly for nested services |
| Safe Codex Config | [`.codex/config.toml`](.codex/config.toml) | Defaults to `workspace-write` sandbox + `on-request` approvals + MCP table |
| Fix CI Skill | [`.agents/skills/gh-fix-ci/SKILL.md`](.agents/skills/gh-fix-ci/SKILL.md) | Pulls failing GitHub Actions logs, reproduces locally, applies minimal fix |
| PR Surgical Review Skill | [`.agents/skills/pr-surgical-review/SKILL.md`](.agents/skills/pr-surgical-review/SKILL.md) | Reviews diffs for auth, transactions, error paths, and test coverage |
| Commit & Changelog Skill | [`.agents/skills/commit-and-changelog/SKILL.md`](.agents/skills/commit-and-changelog/SKILL.md) | Generates conventional commits and grouped release notes from git diff |
| GitHub Actions Workflow | [`.github/workflows/codex-pr-check.yml`](.github/workflows/codex-pr-check.yml) | Runs repository validation cleanly on pull requests |

## Quick Install

```bash
git clone https://github.com/c1a1o1/codex-agents-ci-workbench.git
cd codex-agents-ci-workbench
python3 scripts/validate.py
```

Copy into a target repository:

```bash
cp AGENTS.md /path/to/your-repo/
mkdir -p /path/to/your-repo/.codex /path/to/your-repo/.agents
cp .codex/config.toml /path/to/your-repo/.codex/
cp -r .agents/skills /path/to/your-repo/.agents/
```

> **More in this category:** Browse **111+ free AGENTS.md & Rules skills** (866+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules).

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — codex-agents-ci-workbench](https://www.freecodexskills.top/tool/codex-agents-ci-workbench)
- **Browse Category**: [AGENTS.md & Rules on Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
