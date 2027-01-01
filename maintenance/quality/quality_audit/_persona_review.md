# 👥 Persona Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** what three likely users think of this repo's Claude Code setup, from blind reviews by AI models on 2027-01-01.

- 🚦 **Adoption:** all three would try it in one repo, but none would roll it out everywhere yet.
- 🏗️ **Over-Engineering:** all three find it heavy for what it delivers. All cite the [measured runs](../../../docs/other/rules_evidence/rules_measured.md), where dbt work was more consistent but no more correct, at about twice the cost.
- 💪 **Shared Strengths:** all three praise the honest evidence, the installer that can be undone, the blocks on risky deletes and password files, and letting a project's own conventions win.

| Section | What it covers |
|---|---|
| 🎯 [Shared Points](#-shared-points) | What two or more raised, and its status |
| 👥 [Engineer](#️-data-engineer), [analyst](#-data-analyst) and [manager](#-engineering-manager) | Each reader's own view |
| 🔎 [How It Was Run](#-how-it-was-run) | Setup and limits |

## 🎯 Shared Points

Ranked by number of readers, then impact. No issue tracks the open ones yet:

| Point | Raised by | Status |
|---|---|---|
| 🔀 **`git-create-pr`, the skill that raises PRs, assumes this repo's setup:** it needs GitHub's `gh` tool and a PR template, and names size-check scripts that don't install | All three | Open |
| 🧪 **The [getting-started guide](../../../docs/guides/getting_started.md)'s first prompt can look broken:** it promises names such as `mart_`, but Claude follows an existing project's own | All three | Open since [#860](https://github.com/paulf-999/ai-engineering-playbook/pull/860) let those names win |
| 📦 **No smaller install**, such as dbt and Airflow only | All three | Open |
| 🧰 **The getting-started guide's tools list has gaps:** `gh`, a Python package download, and WSL on Windows | All three | Partly fixed: [#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871) added the list, without these |
| 📬 **`git-create-pr` opens a PR without asking first** | All three | Kept by choice, as asking for a PR is the approval. The skill holds back data files ([#859](https://github.com/paulf-999/ai-engineering-playbook/pull/859)) |
| 📖 **README jargon:** "AI-SDLC" and "Selective Context Loading" | All three | Kept by choice, as each has an explanation beside it |
| 📅 **The incremental dbt example can miss rows:** it reloads only the last 3 days, so a longer outage leaves a gap | Engineer, analyst | Open |
| 📂 **Rules may not load when expected:** SQL rules need a `.sql` file, and dbt rules skip `snapshots/` and `macros/` | Engineer, analyst | Open |
| 🔧 **No one place to swap in your own conventions:** a reinstall overwrites edits | Engineer, manager | Open |
| 🗺️ **Planning and pauses feel heavy** for small changes | Engineer, manager | Kept by choice: the [plan sections hook](../../protected_files.md#-never-removed) stays on for everyone |

## 🛠️ Data Engineer

Wants help with dbt models and Airflow DAGs.

- 🚦 **Verdict:** worth trying on one repo, without the optional personal preferences, if the team uses these dbt and Airflow conventions. Otherwise, "expect a modest gain".
- 💚 **Valued:** the check that sends Claude back to run your tests, since it "checks results rather than style".
- 😕 **Put Off By:** rules that could bite:
  - Claude can't read `~/.dbt/profiles.yml`, but the getting-started guide mentions only `.env`.
  - `limit_rows()` makes dev and CI totals wrong by design, and the macro isn't included.
  - The Airflow rules say CI enforces DAG attributes, but the install adds no CI.
- 🛑 **Would Give Up At:** the first new Airflow DAG, whose template imports a shared module that the install doesn't add.
- ✏️ **Would Change First:** ship that module or use plain Airflow without it, then fix the incremental example.

## 📊 Data Analyst

Wants help turning business requests into SQL and dbt models.

- 🚦 **Verdict:** would use it for dbt models in one repo, once a colleague confirms its conventions are theirs, but finds its complexity "high". It "wouldn't help much" with business requests, Looker or Omni.
- 💚 **Valued:** consistent dbt models with every column described, and a warning when totals come from sampled data.
- 😕 **Put Off By:** a setup that feels built for engineers:
  - Nothing covers Looker or Omni, agreeing a metric's definition, or checking a total against a trusted report.
  - It's unclear whether these are the team's rules or one maintainer's.
  - The README never mentions dbt or data, by choice ([#404](https://github.com/paulf-999/ai-engineering-playbook/pull/404)).
- 🛑 **Would Stop At:** committing `.claude/` for the team, which "isn't my call as a newcomer".
- ✏️ **Would Change First:** add an analyst page, from business request to SQL, checks and a dbt model.

## 🧭 Engineering Manager

Is deciding whether to roll it out to a team.

- 🚦 **Verdict:** not yet. Would pilot it for 2 to 4 weeks on one dbt repo with two engineers.
- 💚 **Valued:** evidence including bad results, and a page that admits the [known gaps](../../../docs/guides/claude/ai_guardrails/_known_gaps.md).
- 😕 **Put Off By:** thin proof and missing safeguards:
  - The README says "fast and focused", but the measured dbt runs were slower and cost more.
  - The runs compare the setup with no instructions, not with a short `CLAUDE.md`.
  - GitHub doesn't require a person to approve PRs here, and read-only data access isn't in place.
- 🛑 **Gave Up At:** the [implementation overview](../../../docs/target_architecture/implementation_overview.md), which "doesn't help me decide".
- ✏️ **Would Change First:** add a one-page summary of benefit, cost, risks, what data Claude sees and who maintains it.
- 🤝 **Would Be Convinced By:** less review rework than with a short `CLAUDE.md`, a known monthly cost, and a second person able to maintain it.

## 🔎 How It Was Run

This run followed the [persona rubric](../quality_rubrics/_personas.md), against commit `980296c5`. Git history keeps earlier runs.

- 🤖 **Readers:** three Sonnet models, with one run each.
- 🙈 **Blind Setup:** each had its own clone, without this audit or the persona rubric. A test session confirmed no project instructions leaked in.
- 📖 **Read Only:** none installed anything, so points about behaviour come from the docs and scripts.
