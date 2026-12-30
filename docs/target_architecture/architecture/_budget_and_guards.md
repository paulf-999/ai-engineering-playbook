# 💰 Budget and Guards

**Purpose:** the cap on what loads into every session, and the checks that protect the design. It's part of the [target architecture](../README.md).

## 💰 Always-On Budget

- 📏 **Measure:** the tokens, the units Claude reads text in, that load into every session, estimated as total characters ÷ 4, leaving out HTML comments, which Claude Code strips.
- 📂 **Counted:** the repo root's and `src/claude/`'s `CLAUDE.md` files and their `@` imports, plus rules with no `paths:` setting and skill and agent descriptions in the project's `.claude/` and the global config in `src/claude/`.
- 🚫 **Not Counted:** auto memory's `MEMORY.md`, which Claude Code also loads every session but keeps on each machine, outside the repo, and caps at 200 lines or 25KB.
- 🚧 **Ceiling:** set in the [principles' numbers](../design_principles/01_principles.md#-numbers-and-tests), which say where the number comes from: Anthropic's advice to keep `CLAUDE.md` under 200 lines. It's raised only by a PR that records the maintainer's reason.

## 🛡️ Design Guards

These checks protect the design itself, alongside the repo's other [CI checks](../../../.github/workflows/ci.yml):

| Guard | Fails when | How it runs |
|---|---|---|
| 💰 **Always-on budget** | The estimate exceeds the ceiling | [`claude_validate_always_on_budget.sh`](../../../src/sh/claude_validate_always_on_budget.sh), as a pre-commit hook that CI also runs |
| 📏 **Rule size** | A rule runs over 110 lines, not counting comments or frontmatter | [`test_rules_structure.py`](../../../tests/src/claude/test_rules_structure.py), in the pytest run that CI also runs |
| 📦 **PR size** | A PR changes more files than its limit allows, not counting generated files, unless it's labelled `oversized-pr` | Runs [`git_validate_num_file_changes.sh`](../../../src/sh/git/git_validate_num_file_changes.sh) |
| 📏 **PR lines** | A PR changes more than 200 lines, not counting generated files, unless it's labelled `oversized-pr` | Runs [`git_validate_num_line_changes.sh`](../../../src/sh/git/git_validate_num_line_changes.sh) |
| 🎈 **Over-engineering** | A PR removes 20 or more lines from a file and adds more than twice as many, giving the verdict "Over-engineered = yes". It passes once the PR description says why, on a line starting `Over-engineering reason:` | Runs [`git_validate_pr_growth.sh`](../../../src/sh/git/git_validate_pr_growth.sh) |
| 🚥 **Risk level** | A PR's description ticks no risk level, or several, or ticks `high-risk` without linking a decision record or saying why not, unless Dependabot opened it. It records the author's level but doesn't judge it | Runs [`git_validate_risk_level.sh`](../../../src/sh/git/git_validate_risk_level.sh) |
| 🚶 **Open PRs** | The author has more than 6 PRs ready for review, counting this one and older ones, so the oldest can always merge. Drafts and Dependabot's PRs don't count | Runs [`git_validate_open_prs.sh`](../../../src/sh/git/git_validate_open_prs.sh) |
| 🔖 **Skill versions** | A PR changes an existing skill's files without changing the version in its `skill.contract.yaml` | Runs [`git_validate_skill_versions.sh`](../../../src/sh/git/git_validate_skill_versions.sh) |
| 🔑 **Secret scan** | A PR's commits hold a secret gitleaks recognises, using the settings on `main`, so the PR can't excuse itself | Runs [`git_validate_secret_scan.sh`](../../../src/sh/git/git_validate_secret_scan.sh) |
| 🩺 **pip-audit** | A package pinned in [`requirements.txt`](../../../requirements.txt) has a known vulnerability | [`pip_audit.yml`](../../../.github/workflows/pip_audit.yml), weekly and on PRs that change `requirements.txt` |
| 👤 **Code owners** | A path in [`CODEOWNERS`](../../../.github/CODEOWNERS) no longer exists or names no owner. GitHub shows the owner on PRs touching high-risk paths, but doesn't require their review | [`test_codeowners.py`](../../../tests/github/test_codeowners.py), in the pytest run that CI also runs |

- 📄 **Context Size:** the Rule size guard caps every rule, including on-demand and path-scoped rules, so a single read stays at about 2 pages, far below the 20-page standards document [DORA warns](../reference_material/core/dora_ai_capabilities.md#-findings-worth-carrying-forward) is too much for a model. On-demand files need no limit of their own.

## 🔒 GitHub Settings

These are set on GitHub, not by any file in this repo, and were last checked on 2026-12-30:

- 🏰 **Branch Rules:** the `protect_main` ruleset blocks direct pushes, force-pushes and deletion of `main`, and nobody can bypass it.
- 🚧 **Required Checks:** the same ruleset blocks a merge until the four checks named in [Known Gaps](../../guides/claude/ai_guardrails/_known_gaps.md) pass. Other checks report a failure without blocking.
- 🕵️ **Push Protection:** GitHub rejects a push that holds a type of secret it recognises.
