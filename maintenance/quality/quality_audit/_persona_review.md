# 👥 Persona Review

> [!NOTE]
> **For Repo Maintainers Only:** you don't need this page to install or use the Claude Code instructions.

**Purpose:** the latest blind review by three likely users, following the [persona rubric](../quality_rubrics/_personas.md).

It ran on 2026-12-31 against commit `af55431`. Each run replaces this page, with earlier runs in git history.

- 🤖 **Readers:** three Sonnet models, not people, playing a data engineer (DE), a data analyst (DA) and an engineering manager (EM), with one run each.
- 🙈 **Blind Setup:** each had its own clone, without this page, the rest of the audit or the persona rubric. A test session run the same way quoted no instructions.
- 📖 **Read Only:** none of them installed anything, so points about behaviour come from the docs and scripts.

## 🏗️ Over-Engineering Verdict

No reader uses the word "over-engineered" for the repo, but all three find what it installs heavy for what it delivers. On 2026-11-18 they found the repo heavy only around the installed config.

- 📦 **What You Get:** "It looks heavy" (DE), "high complexity for a modest gain" (DA) and "heavy for what's been shown" (EM). They cite 26 file-triggered rules, 96 on-demand files, and guides a data team may never use.
- 🗺️ **Planning:** all three single out the second Claude that scores long plans. Kept by choice: the [plan review hook](../../protected_files.md#-never-removed).
- 🧪 **Evidence:** all three trust the [measured runs](../../../docs/other/rules_evidence/rules_measured.md), then use them against the config: dbt work was no more correct, at about twice the cost.
- 🚦 **Adoption:** DE and DA would try it in one dbt repo only. EM says "not yet", and wants a two-week pilot of an edited copy.

## 🎯 Shared Points

"Open" means nobody has decided what to do about it yet:

| # | Theme | Raised by | Impact | Status |
|---|---|---|---|---|
| 1️⃣ | **The dbt and Airflow rules fit one team's project, and the [assumptions table](../../../docs/guides/getting_started.md#-what-the-rules-assume) understates it**: it omits the `base` layer, macros such as `limit_rows()`, audit columns and `DockerOperator` | DE, DA, EM | Blocks use | Kept by choice: one team's conventions, changed by PR. Open: the table's gaps |
| 2️⃣ | **No smaller install**: DE wants data guides only, DA an analyst set, and EM a small starter | DE, DA, EM | Confuses | Open |
| 3️⃣ | **More process than expected**, mostly the fixed plan layout and plan scoring | DE, DA, EM | Confuses | Kept by choice: the [plan hooks](../../protected_files.md#-never-removed) stay on for everyone |
| 4️⃣ | **An "Everywhere" install posts PR reviews without showing you first**. The getting-started guide doesn't say so, and [AI Guardrails](../../../docs/guides/claude/ai_guardrails.md) says Claude shows you them | DE, DA, EM | Confuses | Open |
| 5️⃣ | **Results and cost are hard to find**: DA wants them in the getting-started guide and EM in the README, while DE wants plan review's cost spelt out | DE, DA, EM | Confuses | Kept by choice: the evidence sits in `docs/other/`, since [#709](https://github.com/paulf-999/ai-engineering-playbook/pull/709). Open: a line about it elsewhere |
| 6️⃣ | **Setup steps**: your own terminal, `jq`, and choosing between a repo, hooks and preferences | DE, DA, EM | Confuses | Kept by choice: the installer needs a person to confirm |
| 7️⃣ | **An install can replace your `CLAUDE.md` without naming it**: the prompt gives a file count and lists removals, not overwrites, though it backs them up | DE, EM | Confuses | Open |
| 8️⃣ | **dbt's `profiles.yml` isn't in the blocked reads**, though it can hold a Snowflake password | DE, DA | Confuses | Open |
| 9️⃣ | **The README doesn't say who it's for**, and never mentions dbt, Snowflake or Airflow | DA, EM | Confuses | Open: [#404](https://github.com/paulf-999/ai-engineering-playbook/pull/404) removed the line that did |
| 🔟 | **README jargon**: "AI-SDLC" and "Selective Context Loading" | DE, DA | Confuses | Open |
| 1️⃣1️⃣ | **The README leads with the every-project install, while the guide suggests one repo** | DE, EM | Confuses | Open: [#418](https://github.com/paulf-999/ai-engineering-playbook/pull/418) chose the README's order |
| 1️⃣2️⃣ | **Two dbt conventions look questionable**: incremental staging models, and the snapshot settings that blind reviewers scored 2 out of 5 | DE, EM | Confuses | Open |

## 🔁 Earlier Points

Seven of the 10 points from the last run, on 2026-11-18, came up again, and three didn't:

| Point | Raised again? | Now |
|---|---|---|
| 🧰 **Setup prerequisites and switches** | Yes: DE, DA, EM | Point 6. No reader would stop there for good |
| 🏷️ **One team's conventions** | Yes: DE, DA, EM | Point 1, now the main blocker |
| 🔧 **Installing changes behaviour** | Yes: DE, DA, EM | Points 3 and 4 |
| 🗄️ **Maintainer material outweighs the product** | No | The complaint moved to what's installed. The clones left some of this material out |
| 😀 **Emoji density** | No | |
| 📖 **Jargon** | Yes: DE, DA | Point 10. It's now the README's, and both praise the guide's glossary |
| 🎯 **No single recommended command** | Yes: DE, EM | Point 11. [#384](https://github.com/paulf-999/ai-engineering-playbook/pull/384) fixed it, then [#418](https://github.com/paulf-999/ai-engineering-playbook/pull/418) reversed the order |
| 👋 **README doesn't say who it's for** | Yes: DA, EM | Point 9. [#384](https://github.com/paulf-999/ai-engineering-playbook/pull/384) fixed it, then [#404](https://github.com/paulf-999/ai-engineering-playbook/pull/404) removed the line |
| 📏 **Airflow and infra guides unmeasured** | No | Since measured, and DE cites the Airflow results |
| 👤 **Preferences read as one person's taste** | Yes: DE | [#411](https://github.com/paulf-999/ai-engineering-playbook/pull/411) made them install by default |

## 💬 Single-Reader Points

- 🛠️ **DE:** the Airflow guide gives `airflow dags backfill`, which Airflow 3 replaced with `airflow backfill create`, `sql.md` asks for keys such as `order_id` while the dbt convention uses `"KEY"`, and merged branches are deleted without asking.
- 📊 **DA:** `limit_rows()` can make dev totals wrong, and there's no guide to business requests, dbt releases, Looker or Omni. `dbt.md` asks for `dbt test` before a PR, but not a build.
- 🧭 **EM:** `git-create-pr` stops in a repo with no PR template, which the install doesn't add. EM also wants a named owner, and a comparison with a one-page `CLAUDE.md`.

## 💪 Shared Strengths

All three readers named the same three:

- 📊 **Honest Evidence:** the measured runs report the weak results too.
- 🧯 **Careful Installer:** it asks for a typed confirmation, backs up what it replaces and can be undone.
- 🔒 **Safety Defaults:** `rm -rf` and reads of `.env` and key files are blocked.
