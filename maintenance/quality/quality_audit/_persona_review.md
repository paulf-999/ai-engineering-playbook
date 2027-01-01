# 👥 Persona Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** what three likely users think of this repo's Claude Code setup, from blind reviews by AI models on 2027-01-01.

- 🚦 **Adoption:** all three would try it in one repo, but none would roll it out everywhere yet.
- 🏗️ **Over-Engineering:** all three find it heavy to understand or own for what it delivers, though light to load. All cite the [measured runs](../../../docs/other/rules_evidence/rules_measured.md), where dbt work was more consistent but no more correct, at about twice the cost.
- 💪 **Shared Strengths:** all three praise the honest evidence, the installer that can be undone, and letting a project's own conventions win.

| Section | What it covers |
|---|---|
| 🎯 [Shared Points](#-shared-points) | What two or more raised, and its status |
| 👥 [Engineer](#️-data-engineer), [analyst](#-data-analyst) and [manager](#-engineering-manager) | Each reader's own view |
| 🔎 [How It Was Run](#-how-it-was-run) | Setup and limits |

## 🎯 Shared Points

Ranked by number of readers, then impact. No issue tracks the open ones yet:

| Point | Raised by | Status |
|---|---|---|
| 🧩 **The dbt and Airflow rules rely on code the install doesn't add**, such as `limit_rows()`, and nothing helps a team check whether they fit | All three | Open, though the [getting-started guide](../../../docs/guides/getting_started.md#-what-the-rules-assume) lists what they assume |
| 📖 **The README doesn't say** it's for dbt, Airflow and Snowflake teams, or what it costs | All three | Kept by choice, to keep the README [short and plain](https://github.com/paulf-999/ai-engineering-playbook/pull/404). The getting-started guide says both |
| 🔧 **No one place to swap in your own conventions:** a reinstall overwrites edits | Engineer, manager | Open |
| 📦 **No smaller install**, such as data engineering only, or safety and workflow only | Engineer, manager | Open |
| 📂 **Rules may not load when expected:** dbt rules skip `snapshots/` and `macros/`, and SQL asked for in chat may get none | Engineer, analyst | Open |
| 🔢 **`limit_rows()` makes dev totals wrong by design** | Engineer, analyst | Partly fixed: the [macro's rule](../../../src/claude/rules/on_demand/style_guides/dbt/_macros_and_keys_team_conventions.md) has Claude warn you, but the guide doesn't |
| 🔑 **Claude can't read `~/.dbt/profiles.yml`**, but the guide mentions only `.env` | Engineer, analyst | Open |
| 📸 **The snapshot convention scored lowest** in blind review, at 2 out of 5 | Engineer, manager | Open, as the [governance audit](../governance_audit.md#-what-needs-a-decision) notes |
| 📬 **`git-create-pr`, the skill that raises PRs, opens one without asking first** | Analyst, manager | Kept by choice, as asking for a PR is the approval, though the guide doesn't say so |
| 🗺️ **Planning and go-aheads feel heavy** for small changes | Engineer, manager | Kept by choice: the [plan sections hook](../../protected_files.md#-never-removed) stays on for everyone |

## 🛠️ Data Engineer

Wants help with dbt models and Airflow DAGs.

- 🚦 **Verdict:** would install it in one dbt repo, but only one that "already has a clear style of its own". Wouldn't start a new dbt or Airflow project with it.
- 💚 **Valued:** the blocked commands, which they'd want "even without the style rules", and sound basics such as DAGs that are safe to rerun.
- 😕 **Put Off By:** conventions that could surprise them:
  - Staging models are incremental by default, where dbt Labs suggests views.
  - Editing only a DAG's `config.yaml` doesn't load the Airflow rules.
  - The example DAG code uses `from airflow import DAG`, where they'd expect `airflow.sdk` on Airflow 3.
- 🛑 **Would Give Up At:** changing a convention they dislike, since editing the playbook and reinstalling "makes me a maintainer".
- ✏️ **Would Change First:** make the team conventions opt-in for new projects, or ship the missing macros and shared Airflow module.

## 📊 Data Analyst

Wants help turning business requests into SQL and dbt models.

- 🚦 **Verdict:** would try it for dbt models in their own copy of one repo, without committing it for the team yet.
- 💚 **Valued:** Claude asking when a request is ambiguous, which "matters more to me than any formatting rule", and checking before multi-file changes.
- 😕 **Put Off By:** gaps for someone who isn't an engineer:
  - Nothing covers Looker, Omni or getting a model into production.
  - "AI-SDLC" and "Selective Context Loading" in the README "mean nothing to me".
  - The guide lists tools such as `jq`, but not how to check for or install them.
- 🛑 **Would Stall At:** working out whether the rules fit their project's macros and columns.
- ✏️ **Would Change First:** add an analyst path to the getting-started guide, saying what helps with SQL and dbt, and that dashboards aren't covered.

## 🧭 Engineering Manager

Is deciding whether to roll it out to a team.

- 🚦 **Verdict:** not for the whole team yet. Would pilot it for three weeks on one dbt repo with two engineers.
- 💚 **Valued:** blocked commands that cover credentials the team really has, a page that admits the [known gaps](../../../docs/guides/claude/ai_guardrails/_known_gaps.md), and the PR risk rating.
- 😕 **Put Off By:** thin proof and unclear safeguards:
  - Claude scored 98% without the rules in a tidy Airflow repo, so a mature repo may gain little.
  - A one-repo install leaves out the check that tests ran, unless you add `HOOKS=1`.
  - The `jq` warning doesn't say who loses protection without it.
  - The guide's list of tools leaves out the Atlassian connection the Jira skill needs.
  - Nothing makes a person approve each PR.
- 🛑 **Would Give Up At:** the list of bespoke guardrails, and the [implementation overview](../../../docs/target_architecture/implementation_overview.md), "a file map for checking claims".
- ✏️ **Would Change First:** put a manager's summary in the README: who it's for, what it costs, and what's proven.
- 🤝 **Would Be Convinced By:** a pilot with fewer PRs sent back, no more failures, a justified cost, and a named person to maintain the team's copy.

## 🔎 How It Was Run

This run followed the [persona rubric](../quality_rubrics/_personas.md), against commit `433ca7c`. Git history keeps earlier runs.

- 🤖 **Readers:** three Sonnet models, with one run each.
- 🙈 **Blind Setup:** each had its own clone, without this audit or the persona rubric. A test session confirmed no project instructions leaked in.
- 📖 **Read Only:** none installed anything, so points about behaviour come from the docs and scripts.
