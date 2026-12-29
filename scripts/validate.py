#!/usr/bin/env python3
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check_toml(rel):
    fp = os.path.join(ROOT, rel)
    with open(fp, "r", encoding="utf-8") as f:
        txt = f.read()
    try:
        import tomllib
        data = tomllib.loads(txt)
    except ImportError:
        assert "approval_policy" in txt and "sandbox_mode" in txt, "TOML missing required keys"
    else:
        assert data.get("sandbox_mode") == "workspace-write"
        assert data.get("approval_policy") == "on-request"


def check_skill(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        txt = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    assert m and "name:" in m.group(1) and "description:" in m.group(1), f"Bad frontmatter: {rel}"


def main():
    check_toml(".codex/config.toml")
    assert os.path.isfile(os.path.join(ROOT, "AGENTS.md"))
    assert os.path.isfile(os.path.join(ROOT, "examples/monorepo-subpackage-AGENTS.md"))
    assert os.path.isfile(os.path.join(ROOT, ".github/workflows/codex-pr-check.yml"))
    for s in [
        ".agents/skills/gh-fix-ci/SKILL.md",
        ".agents/skills/pr-surgical-review/SKILL.md",
        ".agents/skills/commit-and-changelog/SKILL.md",
    ]:
        check_skill(s)
    print("codex-agents-ci-workbench: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
