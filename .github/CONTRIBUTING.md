# 🤝 Contributing

**Purpose:** the branch, commit and PR conventions every contribution to this repo follows.

Before your first commit, activate a virtualenv (see the [virtualenv setup guide](../docs/guides/virtualenv_setup.md)) and run `make deps`, which installs the pre-commit hooks these conventions rely on.

## 🌱 Branching

- 📖 **Strategy:** follow the [Git branching strategy](../docs/guides/git_branching_strategy.md).
- 🛂 **Checked:** a pre-commit hook rejects branch names that break it.

## 📝 Commits

- 📐 **Format:** write `type(scope): imperative description`, following [Conventional Commits](https://www.conventionalcommits.org/).
  - **Type:** the kind of change, such as `feat`, `fix` or `docs`.
  - **Scope:** the area of the repo affected, such as `makefile` or `ci`.
- 🛂 **Checked:** a commit-message hook rejects any message that doesn't match the format.

<details><summary>Show two valid messages</summary>

- `feat(pre-commit): add ruff`
- `fix(makefile): run pytest from make test`

</details>

## 🔀 Pull Requests

- 📄 **Template:** fill in the [PR template](pull_request_template.md), adding any extra section its hidden comment calls for.
- 🔤 **Title:** use the commit format, because a squash merge makes the title the commit message on `main`.
- 🤖 **AI PR standards:** follow the [AI PR standards](../ai_pr_standards.md) in any PR that uses AI.
- 📏 **Size:** keep each PR within the file and line limits CI checks, which don't count generated files such as lock files.
  - **Limits:** set in [`git_validate_num_file_changes.sh`](../src/sh/git/git_validate_num_file_changes.sh) and [`git_validate_num_line_changes.sh`](../src/sh/git/git_validate_num_line_changes.sh), with the generated-file patterns in [`_git_pr_size_utils.sh`](../src/sh/git/_git_pr_size_utils.sh).
  - **Exception:** for one bulk change that must land together, such as a rename, a maintainer adds the `oversized-pr` label, and the description says why.
- 💥 **Breaking change:** tick it if it applies, and describe the rollout impact.
- 🚥 **Risk level:** tick exactly one, by the harm a failure could do, since CI fails a PR that ticks none or several.
- 🎯 **Scope:** list each folder or file the PR changes in its Scope section, since CI fails a changed file outside them, unless a maintainer adds the `scope-exempt` label for a repo-wide change.

### ✅ Before raising a PR

- 🪝 **Pre-commit hooks:** fix what they flag, rather than skipping them with `--no-verify`.
- 🧪 **Done:** meet [Done means](../CLAUDE.md) in `CLAUDE.md` before raising the PR.
- 📊 **Scores:** leave the [quality audit](../maintenance/quality/quality_audit.md) as it is, since each regular review re-scores the repo, and checks tests and rules against their checklists, in one PR.

## 🚀 Releases

A release tags `main` once merged PRs are worth installing together.

- 🔢 **Version:** tag `vMAJOR.MINOR.PATCH`, per [Semantic Versioning](https://semver.org/). Below `1.0.0`, bump MINOR for features or breaking changes and PATCH for fixes only.
- 📝 **Notes:** open with one line on what the release delivers, then up to 5 emoji bullets, with file links pinned to the tag.
- 🛠️ **Publish:** run `gh release create vX.Y.Z --target main --title vX.Y.Z --notes-file <notes.md>`.

## 🏷️ File naming

- 🔡 **Rule:** follow the [naming standards](../src/claude/rules/always_on/01_standards/naming_standards.md), including snake_case, which the Claude config also loads in every session.
- 📌 **Exceptions:** conventional names such as `README.md`, `CLAUDE.md` and `Makefile`.

## 🛠️ Authoring rules, skills and agents

- 📖 **Guide:** follow the [authoring guide](../docs/guides/authoring_guide.md) to build a new rule, skill or agent for `src/claude/`.
