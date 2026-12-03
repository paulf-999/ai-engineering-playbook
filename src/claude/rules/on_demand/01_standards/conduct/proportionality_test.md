# 📏 Proportionality Test

**Purpose:** match the size of a fix to how critical and painful the problem is, so a low-priority problem doesn't get bespoke code someone must maintain.

## 🔍 Measure the Problem

State the problem in one sentence, then put a number on it before judging any fix:

- ⏱️ **Severity:** how bad it is each time, such as a hook's typical and worst runtime, minutes lost or a failure rate.
- 🔁 **Frequency:** how often it happens, such as per commit, per day or per sprint.
- 👥 **Reach:** how many people it affects.
- 🔮 **Observed:** whether it has happened, since a hypothetical problem needs no fix yet.
- 📭 **No Data:** if you can't measure it, say so and give the cheapest way to find out before building anything.

## 🎯 Score How Critical It Is

Score it with MoSCoW (Must, Should, Could, Won't), and list the existing controls that already cover it, such as a CI check, review or an escape hatch like `--no-verify`. Each control lowers the score.

- 🔴 **Must:** nothing else covers it, and a failure reaches production, data or security.
- 🟠 **Should:** it matters, but a workaround or later gate exists.
- 🟡 **Could:** nice to have, since another control already catches it.
- ⚪ **Won't:** not worth doing now.

## 🧰 Config before Code

Rule out the cheap options in order, moving on only when the one before can't do the job:

1. Do nothing: accept it, or use the existing escape hatch.
2. Change config: a setting, flag or built-in option.
3. Reuse a feature of a tool already in the stack.
4. Write bespoke code, with an owner and tests.

## 💰 Weigh Cost against Saving

- 💸 **Build Cost:** the time to write, test and review it.
- 🔧 **Carry Cost:** an owner, tests, docs and upgrades when the tools it depends on change.
- 📈 **Saving:** severity × frequency × reach over a year.
- ✅ **Proceed:** only if the saving beats build plus carry cost, and the fix's weight fits its MoSCoW score.

## ⚖️ Verdict

| MoSCoW | Acceptable fix |
|---|---|
| 🔴 Must | Bespoke code, if config can't do it |
| 🟠 Should | Config or reuse, and bespoke code only with measured pain |
| 🟡 Could | Config or nothing, since bespoke code is over-engineering |
| ⚪ Won't | Nothing |

Give the verdict as "proportionate" or "over-engineered", name the cheaper option, and credit the real problem even when the fix is too heavy.

When the user asked for the heavier fix, flag it and offer the cheaper option first, then build the heavier fix only if they still want it.

## 🧪 Worked Example

A developer wants a bespoke script that switches SQLFluff, a SQL linter, between its dbt and jinja templaters to speed up a slow pre-commit hook.

- 🔍 **Measure:** the hook is slow locally, so time it to confirm.
- 🟡 **Score:** Could, since CI runs the same lint as the gate and `--no-verify` is an escape hatch.
- 🧰 **Config First:** pre-commit uses `templater = jinja`, with `apply_dbt_builtins = True` and `load_macros_from_path` for macros, while CI keeps the dbt templater.
- ⚖️ **Verdict:** over-engineered. Slow hooks are a real problem that trains people to skip them, but config fixes it with no new code to own.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/behaviour.md`](../../../always_on/01_standards/behaviour.md), before proposing or approving a new script, tool, hook or pipeline, or when asked if a change is over-engineered.
