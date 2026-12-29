# ADR 0010: ADRs and Change Plans Share a Decisions Folder

- **Status:** superseded by 0012
- **Date:** 2026-12-28
- **Risk Level:** high-risk

## 🧩 Problem

Architecture decision records (ADRs) say why a lasting rule exists, and change plans say what was agreed for one change. Both record decisions, but they sat apart in `docs/adr/` and `docs/claude_change_plans/`, among folders of guides and design docs.

## 🔀 Options Considered

| Option | Pros | Cons |
|---|---|---|
| ✅ Move both into `docs/decisions/` | One place to find what was decided and why | Links to the old paths on `main` break, and a repo using the old plans folder must move it |
| ❌ Leave them apart | Nothing to move | Readers must know which folder holds which kind of decision |
| ❌ Move both, and accept the old plans path too | No repo has to move its folder | Two paths to check in the skill and the size check, for good |

## ✅ Decision

- 📜 **ADRs:** they sit in `docs/decisions/adr/`, with the records in `log/`, and a high-risk PR links its ADR there.
- 📝 **Change Plans:** `git-create-pr` commits `1_intent.md`, `2_spec.md` and `3_plan.md`, numbered in reading order, to `docs/decisions/claude_change_plans/YYYY/MM/<change>/`, when the change has a saved plan.
  - **Month:** the year and month come from the date that starts the change's folder name, which keeps that date.
  - **In the PR:** one bullet links the files.
- 🔀 **Opt-In:** plans are committed only in a repo that has a `docs/decisions/claude_change_plans/` folder, and the old paths aren't recognised.
- 📏 **Size Limits:** those three files don't count towards the limits in [ADR 0007](0007_pr_size_cap_open_label.md).

## ⚖️ Consequences

- ➕ **Easier:** readers find every decision, large or small, under one folder.
- ➖ **Harder:** a repo that still has `docs/claude_change_plans/` shares no plans until it moves the folder.
- 🔁 **To Change It:** delete `docs/decisions/claude_change_plans/` to stop sharing in one repo, or supersede this ADR to stop everywhere.
