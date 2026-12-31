# 👥 Persona Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** the latest blind review by three likely users, following the [persona rubric](../quality_rubrics/_personas.md).

It ran on 2026-12-31 against commit `75ed011`, the day's second run, after personal preferences became opt-in in [#842](https://github.com/paulf-999/ai-engineering-playbook/pull/842). Each run replaces this page, with earlier runs in git history.

- 🤖 **Readers:** three Sonnet models, not people, playing a data engineer (DE), a data analyst (DA) and an engineering manager (EM), with one run each.
- 🙈 **Blind Setup:** each had its own clone, without this page, the rest of the audit or the persona rubric. A test session run the same way quoted no instructions.
- 📖 **Read Only:** none of them installed anything, so points about behaviour come from the docs and scripts.

## 🏗️ Over-Engineering Verdict

No reader uses the word "over-engineered", but all three still find the setup heavy for what it delivers. DE and DA now count having preferences off by default as a strength.

- 📦 **What You Get:** "The complexity is high for that" (DE), "It's heavy for my job" (DA) and "Too high for what's proven" (EM). They cite 26 file-triggered rules and 96 on-demand files, and DE and DA would use only a few topics.
- 🧪 **Evidence:** all three trust the [measured runs](../../../docs/other/rules_evidence/rules_measured.md), then use them against the config: dbt work was more consistent but no more correct, at about twice the cost.
- 🗺️ **Planning:** DE and EM mention more pauses and planning steps, but nobody raises the second Claude that scores long plans, now a preference.
- 🚦 **Adoption:** DE would try it in one repo, on a branch. DA would use it only if their dbt project already matches the layout. EM says "not yet", and wants a small pilot on a trimmed copy.

## 🎯 Shared Points

"Open" means the maintainer hasn't decided what to do yet, and no issue tracks it:

| # | Theme | Raised by | Impact | Status |
|---|---|---|---|---|
| 1️⃣ | **One team's conventions apply even where a project differs**, as the [getting-started guide](../../../docs/guides/getting_started.md#-what-the-rules-assume) said. DE would likely give up at changing one, DA at a dbt project laid out differently, and EM can't leave them out | DE, DA, EM | Blocks use | Fixed after this run in [#860](https://github.com/paulf-999/ai-engineering-playbook/pull/860): Claude follows a project's own clear pattern |
| 2️⃣ | **No smaller install**: DE wants dbt, Airflow, SQL and Python, DA wants SQL, dbt and git, and EM wants the core, standards and conventions split | DE, DA, EM | Confuses | Open |
| 3️⃣ | **`git-create-pr` assumes this repo's setup**: it needs a PR template and targets `main`. DA and EM add that it names check scripts that don't install | DE, DA, EM | Confuses | Open |
| 4️⃣ | **Setup steps**: your own terminal, `jq` and other tools. DE and EM add that a teammate without `jq` can't submit a plan | DE, DA, EM | Confuses | Partly fixed after this run in [#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871): the [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) lists the tools first. Kept by choice: the installer needs a person to confirm |
| 5️⃣ | **The README doesn't give the results or cost**: DE and DA want it to say the gain is consistency, not correctness, and EM wants a one-page summary with the cost | DE, DA, EM | Confuses | Partly fixed after this run in [#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871): the [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) gives both. Kept by choice: the README leaves them out, and the evidence sits in `docs/other/`, since [#709](https://github.com/paulf-999/ai-engineering-playbook/pull/709) |
| 6️⃣ | **`git-create-pr` opens a PR without asking first**, and DA adds that a stray customer CSV could be pushed | DA, EM | Confuses | Partly fixed after this run: [#859](https://github.com/paulf-999/ai-engineering-playbook/pull/859) holds data files back. Kept by choice: asking for a PR is the approval |
| 7️⃣ | **The README doesn't say who it's for**, and never mentions dbt, Snowflake or Airflow | DA, EM | Confuses | Partly fixed after this run in [#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871): the [getting-started guide](../../../docs/guides/getting_started.md#-is-it-for-you) says so. Kept by choice: the README doesn't, since [#404](https://github.com/paulf-999/ai-engineering-playbook/pull/404) |
| 8️⃣ | **README jargon**: "AI-SDLC" and "Selective Context Loading" | DE, DA | Confuses | Kept by choice: each label has a plain explanation beside it |
| 9️⃣ | **The README leads with the every-project install, while the guide suggests one repo** | DE, DA | Confuses | Fixed after this run in [#871](https://github.com/paulf-999/ai-engineering-playbook/pull/871): both give one repo first |
| 🔟 | **Conventions name code the install doesn't add**, such as `your_dags_package` | DE, EM | Confuses | Fixed after this run in [#872](https://github.com/paulf-999/ai-engineering-playbook/pull/872): the rule calls it a placeholder. [#835](https://github.com/paulf-999/ai-engineering-playbook/pull/835) had already said so in the guide |
| 1️⃣1️⃣ | **More pauses and planning than expected** | DE, EM | Confuses | Kept by choice: the [plan sections hook](../../protected_files.md#-never-removed) stays on for everyone |
| 1️⃣2️⃣ | **The AI Guardrails guide describes checks that don't install** | DE, EM | Confuses | Partly fixed after this run: [#848](https://github.com/paulf-999/ai-engineering-playbook/pull/848) says which parts you set up yourself |
| 1️⃣3️⃣ | **Rules and their examples disagree**, such as a rule for singular names beside plural examples, and a `base_orders` CTE that reads a raw source though `base` is a dbt layer | DE, DA | Polish | Fixed after this run in [#872](https://github.com/paulf-999/ai-engineering-playbook/pull/872): the example table is singular, and the CTE is now `import_orders` |

## 🔁 Earlier Points

Eight of the 12 points from the day's first run, against commit `af55431`, came up again, and four didn't:

| Point | Raised again? | Now |
|---|---|---|
| 🏷️ **One team's conventions** | Yes: DE, DA, EM | Point 1. [#835](https://github.com/paulf-999/ai-engineering-playbook/pull/835) filled the gaps in the guide's table |
| 📦 **No smaller install** | Yes: DE, DA, EM | Point 2 |
| 🗺️ **More process than expected** | Yes: DE, EM | Point 11. [#842](https://github.com/paulf-999/ai-engineering-playbook/pull/842) made plan scoring opt-in |
| 📬 **PR reviews posted without showing you** | No | [#842](https://github.com/paulf-999/ai-engineering-playbook/pull/842) made them opt-in |
| 💰 **Results and cost hard to find** | Yes: DE, DA, EM | Point 5 |
| 🧰 **Setup steps** | Yes: DE, DA, EM | Point 4 |
| 📄 **An install can replace your `CLAUDE.md` unnamed** | No | Fixed in [#839](https://github.com/paulf-999/ai-engineering-playbook/pull/839). DA and EM now praise the list of files it replaces |
| 🔐 **dbt's `profiles.yml` can be read** | No | Fixed in [#836](https://github.com/paulf-999/ai-engineering-playbook/pull/836). DA now praises the block |
| 👋 **README doesn't say who it's for** | Yes: DA, EM | Point 7 |
| 📖 **README jargon** | Yes: DE, DA | Point 8 |
| 🎯 **README and guide suggest different installs** | Yes: DE, DA | Point 9 |
| 🧊 **Two questionable dbt conventions** | No | Open: neither convention has changed |

## 💬 Single-Reader Points

- 🛠️ **DE:** Claude runs `git reset` before each commit, which loses a selection staged with `git add -p` (fixed after this run in [#861](https://github.com/paulf-999/ai-engineering-playbook/pull/861)). The Airflow guide gives `airflow dags backfill`, which Airflow 3 replaced with `airflow backfill create` (fixed after this run in [#872](https://github.com/paulf-999/ai-engineering-playbook/pull/872)). The getting-started guide names only `.env` files as blocked, not the others. Plain `make` installs everywhere, though it asks first.
- 📊 **DA:** `limit_rows()` on intermediate steps can make dev totals wrong (fixed after this run in [#858](https://github.com/paulf-999/ai-engineering-playbook/pull/858)). Nothing blocks `dbt run --target prod`. There's no Looker or Omni guide, and no example that starts from a business request.
- 🧭 **EM:** a one-repo install leaves out the check that tests ran, unless you add `HOOKS=1`. Windows needs WSL, which only a contributor page says. EM also wants a named owner, and preferences moved out of the repo.

All three readers named the same two strengths: measured runs that report the weak results too, and a careful installer that backs up and can be undone. DA and EM also praise the blocks on risky deletes and password files.
