# 🤝 Contributing

**Purpose:** the branch, commit and PR conventions every contribution to this repo follows.

Before your first commit, activate a virtualenv ([how](../docs/guides/virtualenv_setup.md)) and run `make deps`, which installs the pre-commit hooks these conventions rely on.

| To | See |
|---|---|
| 🌱 Branch or commit | [Branches and Commits](#-branches-and-commits) |
| 🔀 Raise a PR | [Pull Requests](#-pull-requests) |
| 🏷️ Name a file | [File Naming](#️-file-naming) |
| 🛠️ Build a new rule, skill or agent for `src/claude/` | Follow the [authoring guide](../docs/guides/claude/authoring_guide.md) |
| 🚀 Publish a release | [Releases](#-releases) |

## 🌱 Branches and Commits

Pre-commit and commit-message hooks reject any that break these:

- 🌱 **Branches:** follow the [Git branching strategy](../docs/guides/git_branching_strategy.md).
- 📝 **Commits:** write `type(scope): imperative description`, following [Conventional Commits](https://www.conventionalcommits.org/), such as `feat(pre-commit): add ruff` or `fix(makefile): run pytest from make test`.
  - **Type:** the kind of change, such as `feat`, `fix` or `docs`.
  - **Scope:** the area affected, such as `makefile` or `ci`.

## 🔀 Pull Requests

### ✅ Before Raising a PR

- 🪝 **Pre-commit Hooks:** fix what they flag, rather than skipping them with `--no-verify`.
- 🧪 **Done:** meet [Done means](../CLAUDE.md).
- 📊 **Scores:** leave the [quality audit](../maintenance/quality/quality_audit.md) as it is, since each regular review re-scores the repo, and checks tests and rules against their checklists, in one PR.

### ✍️ Writing the PR

- 📄 **Template:** fill in the [PR template](pull_request_template.md), plus any extra section it calls for.
- 🔤 **Title:** use the commit format, because a squash merge makes the title the commit message on `main`.
- 🤖 **AI PR Standards:** follow the [AI PR standards](ai_pr_standards.md) in any PR that uses AI.

### 🚥 Risk Level

Tick exactly one level, by the harm a failure could do, since CI fails a PR that ticks none or several.

- 🔴 **`high-risk`:** also link its [ADR](../docs/decisions/adr/README.md), or say why not.
- 💥 **Breaking Change:** tick `high-risk`, and say what breaks, who's affected and how to migrate or revert.

### 📏 Size

Stay within the limits CI checks:

- 🔢 **Files and Lines:** set in [`git_validate_num_file_changes.sh`](../src/sh/git/git_validate_num_file_changes.sh) and [`git_validate_num_line_changes.sh`](../src/sh/git/git_validate_num_line_changes.sh).
- 🚫 **Not Counted:** generated files such as lock files, by the patterns in [`_git_pr_size_utils.sh`](../src/sh/git/_git_pr_size_utils.sh), or a change's three [plan files](../docs/decisions/claude_change_plans/README.md).
- 🎟️ **Exception:** for one bulk change that must land together, such as a rename, anyone adds the `oversized-pr` label, and the description says why.

## 🏷️ File Naming

Follow the [naming standards](../src/claude/rules/always_on/01_standards/naming_standards.md), including snake_case, which the Claude config also loads every session. Conventional names such as `README.md`, `CLAUDE.md` and `Makefile` are exceptions.

## 🚀 Releases

A release tags `main` once merged PRs are worth installing together.

- 🔢 **Version:** tag `vMAJOR.MINOR.PATCH`, per [Semantic Versioning](https://semver.org/). Below `1.0.0`, bump MINOR for features or breaking changes and PATCH for fixes only.
- 📝 **Notes:** open with one line on what the release delivers, then up to 5 emoji bullets, file links pinned to the tag.
- 🛠️ **Publish:** run `gh release create vX.Y.Z --target main --title vX.Y.Z --notes-file <notes.md>`.
