# 👥 Persona Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

A blind review of this repo's Claude Code setup by AI models playing three likely users: a data engineer, a data analyst and an engineering manager. All three found it heavy for what it delivers, and **2 shared points are still open**: there's no smaller install, and the skill that raises PRs assumes this repo's setup. The run was on 2026-12-31.

| Section | What it tells you |
|---|---|
| 🏗️ [Over-Engineering Verdict](#️-over-engineering-verdict) | How heavy the setup felt, and who would adopt it |
| 🎯 [Shared Points](#-shared-points) | What two or more readers raised, and what's left to do |
| 💬 [Single-Reader Points](#-single-reader-points) | What only one reader raised |
| 🔎 [How It Was Run](#-how-it-was-run) | The setup and its limits |

## 🏗️ Over-Engineering Verdict

No reader uses the word "over-engineered", but all three still find the setup heavy for what it delivers. The engineer and analyst now count having preferences off by default as a strength.

- 📦 **What You Get:** "The complexity is high for that" (engineer), "It's heavy for my job" (analyst) and "Too high for what's proven" (manager). They cite 26 file-triggered rules and 96 on-demand files, and the engineer and analyst would use only a few topics.
- 🧪 **Evidence:** all three trust the [measured runs](../../../docs/other/rules_evidence/rules_measured.md), then use them against the config: dbt work was more consistent but no more correct, at about twice the cost.
- 🗺️ **Planning:** the engineer and manager mention more pauses and planning steps, but nobody raises the second Claude that scores long plans, now a preference.
- 🚦 **Adoption:** the engineer would try it in one repo, on a branch. The analyst would use it only if their dbt project already matches the layout, though since the run Claude follows a project's own clear pattern ([#860](https://github.com/paulf-999/ai-engineering-playbook/pull/860)). The manager says "not yet", and wants a small pilot on a trimmed copy.

## 🎯 Shared Points

Each table ranks its points by how many readers raised them, then by impact. All of these confuse readers rather than block use, and points fixed since the run are left out.

### 🔓 Still Open

The maintainer hasn't decided what to do yet, and no issue tracks these:

| Point | Raised by |
|---|---|
| 📦 **No smaller install:** the engineer wants dbt, Airflow, SQL and Python, the analyst wants SQL, dbt and git, and the manager wants the core, standards and conventions split | All three |
| 🔀 **`git-create-pr` assumes this repo's setup:** it needs a PR template and targets `main`. The analyst and manager add that it names check scripts that don't install | All three |

The day's first run also raised two questionable dbt conventions. No reader raised them again, but neither has changed.

### 🩹 Partly Fixed

| Point | Raised by | What's left, and why |
|---|---|---|
| 🧰 **Setup steps:** your own terminal, `jq` and other tools. The engineer and manager add that a teammate without `jq` can't submit a plan | All three | The [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) now lists the tools first ([#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871)). The installer still needs a person to confirm, by choice |
| 💰 **The README doesn't give the results or cost:** the engineer and analyst want it to say the gain is consistency, not correctness, and the manager wants a one-page summary with the cost | All three | The [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) now gives both ([#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871)). The README leaves them out by choice, and the evidence sits in `docs/other/` ([#709](https://github.com/paulf-999/ai-engineering-playbook/pull/709)) |
| 📬 **`git-create-pr` opens a PR without asking first:** the analyst adds that a stray customer CSV could be pushed | Analyst, manager | It now holds data files back ([#859](https://github.com/paulf-999/ai-engineering-playbook/pull/859)). It doesn't ask first by choice, as asking for a PR is the approval |
| 👋 **The README doesn't say who it's for:** it never mentions dbt, Snowflake or Airflow | Analyst, manager | The [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) now does ([#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871)). The README doesn't, by choice ([#404](https://github.com/paulf-999/ai-engineering-playbook/pull/404)) |
| 🛡️ **The AI Guardrails guide describes checks that don't install** | Engineer, manager | It now says which parts you set up yourself ([#848](https://github.com/paulf-999/ai-engineering-playbook/pull/848)) |

### 🔒 Kept by Choice

| Point | Raised by | Why it stays |
|---|---|---|
| 📖 **README jargon:** "AI-SDLC" and "Selective Context Loading" | Engineer, analyst | Each label has a plain explanation beside it |
| 🗺️ **More pauses and planning than expected** | Engineer, manager | The [plan sections hook](../../protected_files.md#-never-removed) stays on for everyone |

### 💪 Shared Strengths

All three named measured runs that report the weak results too, and a careful installer that backs up and can be undone. The analyst and manager also praise the blocks on risky deletes and password files, and the list of files an install replaces.

## 💬 Single-Reader Points

Points fixed since the run are left out here too:

- 🛠️ **Engineer:** the getting-started guide names only `.env` files as blocked, not the others. Plain `make` installs everywhere, though it asks first.
- 📊 **Analyst:** nothing blocks `dbt run --target prod`. There's no Looker or Omni guide, and no example that starts from a business request.
- 🧭 **Manager:** a one-repo install leaves out the check that tests ran, unless you add `HOOKS=1`. Windows needs WSL, which only a contributor page says. The manager also wants a named owner, and preferences moved out of the repo.

## 🔎 How It Was Run

This was the day's second run following the [persona rubric](../quality_rubrics/_personas.md), against commit `75ed011`, after personal preferences became opt-in in [#842](https://github.com/paulf-999/ai-engineering-playbook/pull/842). Each run replaces this page, with earlier runs in git history.

- 🤖 **Readers:** three Sonnet models, with one run each.
- 🙈 **Blind Setup:** each had its own clone, without this page, the rest of the audit or the persona rubric. A test session run the same way quoted no instructions.
- 📖 **Read Only:** none of them installed anything, so points about behaviour come from the docs and scripts.
