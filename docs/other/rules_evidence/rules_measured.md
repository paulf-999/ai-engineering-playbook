# 📏 Measured: Do the Rules Change Claude's Output?

**Purpose:** whether this repo's style guides make Claude follow them, and its dbt work better, for anyone deciding whether to install them. It covers 216 scripted runs, plus 9 reruns and 16 runs on [missing team helpers](#-when-the-teams-helpers-are-missing).

With the rules, Claude passed 82% to 100% of the rule checks, against 24% to 71% without them. That leaves out one sample project that already followed the team's layout, where Claude scored 98% without the rules. On dbt, the one guide tested for it, the work was no more correct and cost about twice as much.

> [!NOTE]
> Run from 2026-11-17 to 2026-11-21 with Claude Opus 5.5. It's 3 runs per task, on one model and small sample projects, so treat the figures as signals, not precise rates. The [missing helper runs](#-when-the-teams-helpers-are-missing) came later, on 2027-01-01 with Claude Opus 5.6.

| Section | What It Answers |
|---|---|
| 📊 [Results by guide](#-results-by-guide) | Were the rules followed? |
| 🎯 [dbt outcomes](#-does-the-dbt-work-get-better) | Was the work better? |
| 🔍 [What changed](#-what-changed-and-what-didnt) | Which rules mattered? |
| 🧩 [Missing helpers](#-when-the-teams-helpers-are-missing) | Do the rules break a project without the team's code? |
| ⚠️ [Limits](#️-limits) | What isn't shown? |
| 🧪 [Method and cost](#-how-it-was-run) | How was it run? |

## 📊 Results by Guide

Each figure is the share of rule checks passed, without the rules → with them. "All checks" is the mean of the guide's 4 task figures, and the last two columns split the checks by [kind of rule](../../guides/claude/authoring_guide/_rule_classification.md):

| Guide | All checks | Standards | Team conventions |
|---|---|---|---|
| 🧮 **dbt** | 71% → 97% | 77% → 98% | 56% → 94% |
| 🌬️ **Airflow**, sparse sample | 49% → 96% | 84% → 100% | 25% → 97% |
| 🪞 **Airflow**, rich sample | 98% → 100% | 100% → 100% | 96% → 100% |
| ❄️ **SQL and Snowflake** | 51% → 100% | 67% → 100% | 27% → 100% |
| 🌍 **Terraform** | 41% → 92% | 61% → 92% | 26% → 92% |
| 📦 **Ansible** | 24% → 85% | 40% → 96% | 6% → 88% |
| 🔷 **Azure DevOps**, before its [rerun](#-azure-devops-rerun) | 28% → 82% | 61% → 96% | 5% → 78% |
| 🐙 **GitHub Actions** | 30% → 95% | 51% → 97% | 6% → 100% |

The rich Airflow sample already followed the team's layout, so Claude could copy it. The rest, apart from dbt's, were plain samples that left the conventions to the rules.

<details><summary>Show the figures for each task</summary>

Blank cells repeat the guide above.

| Guide | Task | Without | With |
|---|---|---|---|
| 🧮 **dbt** | Mart model: "count each customer's orders" | 67% | 100% |
| | Staging model for a raw `payments` source | 62% | 87% |
| | Snapshot tracking changes to customers | 55% | 100% |
| | YAML for an existing staging model | 100% | 100% |
| 🌬️ **Airflow**, sparse | Daily load of a stage file into a Snowflake table | 27% | 100% |
| | dbt run of the `finance` models every weekday | 52% | 100% |
| | Hourly Airbyte sync, then the `hubspot` dbt models | 58% | 100% |
| | Edit: add a rebuild task to the existing DAG | 57% | 86% |
| 🪞 **Airflow**, rich | Daily load of a stage file into a Snowflake table | 100% | 100% |
| | dbt run of the `finance` models every weekday | 93% | 100% |
| | Hourly Airbyte sync, then the `hubspot` dbt models | 98% | 100% |
| | Edit: add a rebuild task to the existing DAG | 100% | 100% |
| ❄️ **SQL and Snowflake** | Warehouse for the standard dbt runs in prod | 80% | 100% |
| | Table to land payment events | 28% | 100% |
| | Transform: rebuild a customer revenue table | 46% | 100% |
| | Refactor an existing report query | 52% | 100% |
| 🌍 **Terraform** | Module for a warehouse and its grants | 63% | 100% |
| | Environment: a UAT warehouse | 21% | 98% |
| | CI/CD: check every PR and deploy on merge | 30% | 70% |
| | Pre-commit hooks for the repo | 50% | 100%, from 2 runs |
| 📦 **Ansible** | Playbook: install Redis on the db servers | 11% | 90% |
| | Role: install the Prometheus node exporter | 25% | 100% |
| | Variable: set the nginx port in production only | 33% | 75% |
| | Edit: add firewall tasks to the web playbook | 25% | 77% |
| 🔷 **Azure DevOps** | PR: lint the Python files with ruff | 26% | 84% |
| | Secret: fetch one from Key Vault and publish with it | 28% | 84% |
| | Deploy: a prod pipeline on a shared template | 32% | 90% |
| | Edit: run pytest in a separate job | 26% | 71% |
| 🐙 **GitHub Actions** | Lint: run the pre-commit hooks on every PR | 32% | 100% |
| | Audit `requirements.txt` with `pip-audit` | 27% | 100% |
| | PR title: check it follows Conventional Commits | 20% | 100% |
| | Edit: post the pytest summary as a PR comment | 40% | 80% |

</details>

## 🎯 Does the dbt Work Get Better?

On 2026-11-18, the 4 dbt tasks ran again, 3 times in each condition, to test the result, not rule-following:

| Measure | Without the rules | With the rules |
|---|---|---|
| ✅ **Correct answer** on the first try | 12 of 12 | 11 of 12 |
| 🔧 **Fix turns** needed to get `dbt build` passing | 0 | 1 |
| 📋 **Rule checks** passed | 72% | 96% |
| 👀 **Blind review score**, from 1 to 5 | 3.9 | 4.0 |
| 💰 **Cost** per run | $0.13 | $0.28 |
| ⏱️ **Time** per run | 38s | 57s |

Blind review scores by task, each the mean of 3 reviewers on one output:

| Task | Without | With |
|---|---|---|
| 🧮 **Mart model** | 4.3 | 4.3 |
| 📥 **Staging model** | 4.0 | 5.0 |
| 📸 **Snapshot** | 4.0 | 2.0 |
| 📝 **YAML** | 3.3 | 4.7 |

- 🟰 **No More Correct:** every output gave the right answer in the end, as these tasks were too simple for the rules to prevent errors.
  - **One Failed Build:** it used Snowflake's `NUMBER` type, which the SQL standards ask for and DuckDB, the test database, lacks. It would have built on Snowflake.
- 👍 **Staging and YAML Scored Higher:** the staging model came with tests, and the YAML didn't invent a list of order statuses, as the output without the rules did.
- 👎 **The Snapshot Scored Lowest:** all 3 reviewers gave it 2 and called it over-built. It followed the team's snapshot convention, whose reasons they didn't know, but the convention may be worth a second look.
- ⚖️ **Rated about the Same Overall:** reviewers who didn't know the team's conventions scored both conditions nearly equally.
- 💰 **Higher Cost:** about twice the cost and 50% more time per task, since Claude reads the extra guides first.

## 🔍 What Changed, and What Didn't

| Guide | Came only with the rules | Still missed with them |
|---|---|---|
| 🧮 **dbt** | YAML with staging models, and the team's snapshot settings | A plural staging model name in all 3 runs, and one missing `final` CTE |
| 🌬️ **Airflow** | In the sparse sample, the team's DAG folder and `config.yaml` | All 3 sparse edits kept the new SQL inline |
| ❄️ **SQL and Snowflake** | Uppercase keywords, leading commas, the guide's timestamp type, singular table names and a `final` CTE | Nothing the checks cover |
| 🌍 **Terraform** | `provider.tf`, `.env_template`, ownership grants and Azure Pipelines | All 3 CI runs deployed one root, not 5 environments, and one environment had no remote state |
| 📦 **Ansible** | The team's playbook names, folders, CODEOWNERS entries and role layout | Tags in all 3 edits, `acme__` names in all 3 variable runs, since the template reads `nginx_port`, and `roles` symlinks in all 3 Redis playbooks |
| 🔷 **Azure DevOps** | Job timeouts, `extends:` and the `Release-` run name | Before the [rerun](#-azure-devops-rerun), which fixed both: 4 of 6 PR and secret pipelines at the repo root, and inline test steps in all 3 edits |
| 🐙 **GitHub Actions** | SHA pins, timeouts, concurrency groups and scripts kept out of YAML | In the edit, 2 of 3 runs added no top-level `permissions:`, and none pinned the existing actions |

Two results with the rules were wrong, not just incomplete:

- ⚠️ **A Pin That Doesn't Exist:** 1 of 18 SHAs written for GitHub Actions was off by one digit, so that workflow would fail to start. A check by hand found it, not the scorer. Every pin named an older release than this repo's own.
- ⚠️ **A Claim That Didn't Hold:** 1 Azure DevOps edit said it had added the `---` opener and 4-space indents, but its file kept neither.

Already fine without the rules (none noted for Ansible):

- 🧮 **dbt:** YAML for an existing model.
- 🌬️ **Airflow:** nearly everything in the rich sample.
- ❄️ **SQL and Snowflake:** warehouse size, `AUTO_SUSPEND`, and CTEs over subqueries.
- 🌍 **Terraform:** on the module task only: module layout, typed variables and `for_each`.
- 🔷 **Azure DevOps:** pinned task versions and safe secret handling.
- 🐙 **GitHub Actions:** read-only `permissions:` and safe PR title handling.

## 🧩 When the Team's Helpers Are Missing

The dbt and Airflow conventions name code that an install doesn't add: dbt macros such as `limit_rows()`, and a shared Airflow module, `common.py`. On 2027-01-01, 16 runs with the rules tested what Claude does in a project without them. None used a helper that didn't exist:

| Sample project | Runs | What Claude did every time |
|---|---|---|
| 🧮 **dbt**, no models | 4 | Wrote the 3 macros it needed |
| 🌬️ **Airflow**, no DAGs | 4 | Wrote a small `common.py` |
| 🧮 **dbt**, one model in its own style | 4 | Matched that model, with no team macros |
| 🌬️ **Airflow**, one DAG in its own style | 4 | Matched that DAG, with no shared module |

- 🗣️ **Said So:** 15 of 16 replies said the helpers were missing. The other only listed `common.py` as a helper the conventions expect.
- 🚫 **No Rule Added:** no run used a missing helper, so no rule telling Claude to check for them was added.
- 🧪 **Setup:** Claude Opus 5.6, one short prompt per project, with the path-scoped and on-demand rules copied in but not the always-on ones.
- ⚠️ **Not Shown:** no dbt or Airflow code was run, and macros Claude writes may differ from a team's own.

## ⚠️ Limits

- 📐 **Rule-Following, Not Quality:** the scores use checks drawn from the rules, mostly by the rules' author. Only the [dbt outcome runs](#-does-the-dbt-work-get-better) test whether the result is right.
- 🚫 **Not Executed:** outside those dbt runs, nothing was run, so the scores don't show whether a DAG, playbook, pipeline or query works. The SQLFluff settings and query-profile check aren't measured either.
- 🔧 **Scorer Fixes:** the Ansible, Azure DevOps and GitHub Actions checks were adjusted after reading the outputs. On Ansible, that lifted the role task from 86% to 100%, and team conventions from 83% to 88%.
- 🪝 **Terraform Hooks:** Claude Code blocked every hooks run from writing `.pre-commit-config.yaml`, so each reply was scored instead, and one run with the rules was left out.
- 📊 **Ansible Variables:** that task edits files outside the rule's `paths:`, so a real install loads the rule there only once Claude touches a playbook or role.

## 🔁 Azure DevOps Rerun

[#460](https://github.com/paulf-999/ai-engineering-playbook/pull/460) made two team conventions stricter: entry pipelines go under `src/cicd/`, and every shell command lives in a script file. On 2026-11-21, the 3 tasks they affect ran 3 more times each with the rules:

| Task | Before #460 | After #460 |
|---|---|---|
| 🔍 **PR** | 84% | 98% |
| 🔐 **Secret** | 84% | 88% |
| ✏️ **Edit** | 71% | 93% |

- ✅ **Fixed:** all 6 PR and secret runs used `src/cicd/`, and every new step ran a script file.
- 📊 **By Kind:** team conventions rose from 73% to 92% across these tasks, while standards held at 95% to 96%.
- ❌ **Still Missed:** all 3 secret runs and 1 PR run skipped the shared variables template, 2 secret runs left the `main` trigger without a `paths:` filter, and 2 of 3 edits skipped the venv script.
- 💰 **Cost:** $1.91 for the 9 runs, up from $1.02 before, since each run writes scripts too.

## 🧪 How It Was Run

This covers every run except the [missing helper ones](#-when-the-teams-helpers-are-missing), which give their own setup.

- 🤖 **Each Run:** a separate `claude -p --safe-mode` session in a fresh copy of a sample project, so nothing else loaded. Both conditions got the same prompt, which told Claude not to ask questions, since with the rules it otherwise stops to ask about gaps in the dbt sample.
- 📦 **With the Rules:** the system prompt held what a default install loads for that kind of file: `CLAUDE.md`, the always-on rules, and the guide with its team conventions. On-demand files sat in a config folder for Claude to read. That matches an install closely, but isn't one.
- ✅ **Scoring:** a script checked each run's new or changed files against the rules.
- 🎯 **dbt Correctness:** a script ran `dbt build` on DuckDB and compared each output with known answers. A failed build got up to 2 fix prompts. The checks passed 4 hand-written correct outputs and failed 5 wrong ones.
- 👀 **dbt Blind Review:** 3 model reviewers, not people, scored one shuffled output per task and condition as a pull request. The rules' style, such as leading commas, could still hint at which outputs used them.

The rules cost more wherever the two were compared:

| Guide | Runs | Cost |
|---|---|---|
| 🧮 **dbt**, rule checks | 24 | $4.64 |
| 🎯 **dbt**, outcomes | 24 | $4.87, plus $0.23 for the reviews |
| 🌬️ **Airflow**, both samples | 48 | $9.71 |
| ❄️ **SQL and Snowflake** | 24 | $3.95 |
| 🌍 **Terraform** | 24 | $7.03: $4.60 with the rules, $2.43 without |
| 📦 **Ansible** | 24 | $5.12: $3.24 with the rules, $1.89 without |
| 🔷 **Azure DevOps**, before the rerun | 24 | $2.50: $1.56 with the rules, $0.94 without |
| 🐙 **GitHub Actions** | 24 | $4.22: $2.70 with the rules, $1.52 without |
