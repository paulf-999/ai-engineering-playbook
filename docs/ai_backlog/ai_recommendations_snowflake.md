# ❄️ Snowflake AI Recommendations

**Purpose:** ideas for using AI with Snowflake, a cloud data platform.

**Last Reviewed:** 2026-12-23

Snowflake's AI functions run a model on data from inside a SQL query. The [backlog page](README.md) sets the priority order and lists the statuses an idea can have.

<a id="snow-01"></a>

## 🔐 SNOW-01: Restrict AI Functions to Approved Roles

- 🏷️ **Status:** Idea, with high value and low effort.
- ❓ **Problem:** By default, any role can run AI functions, which risks uncontrolled spend and data exposure.
- 💡 **Recommendation:** Revoke `USE AI FUNCTIONS` from the `PUBLIC` role and grant it to named roles only. Those roles also need a database role such as `CORTEX_USER`, which everyone has through `PUBLIC` by default.
- 👣 **First Step:** Audit current grants, and who has used AI functions in the last 90 days, so nothing breaks. It depends on nothing else.
- ✅ **Done When:** Only approved roles can call AI functions, and spend is monitored.

<a id="snow-02"></a>

## 🗂️ SNOW-02: Classify Free Text

- 🏷️ **Status:** Idea, with medium value and medium effort.
- ❓ **Problem:** Keyword rules for categorising text tend to be brittle and need upkeep.
- 💡 **Recommendation:** Use `AI_CLASSIFY` on free text, such as support tickets or customer notes.
- 👣 **First Step:** Label a sample of about 200 records by hand to measure accuracy against. It depends on SNOW-01, and a named use case with an owner.
- ✅ **Done When:** It beats keyword rules on the labelled sample at an agreed cost.

<a id="snow-03"></a>

## 🕶️ SNOW-03: Mask Personal Data in Free Text

- 🏷️ **Status:** Idea, with high value and medium effort.
- ❓ **Problem:** Free-text columns can hold personal data, which makes them unsafe to share.
- 💡 **Recommendation:** Use `AI_REDACT` to create a masked copy for wider use, but never as the only control.
- 👣 **First Step:** Test it on synthetic records containing known personal data, and count what it misses. It depends on SNOW-01 and security sign-off.
- ✅ **Done When:** Security accepts the measured miss rate.
