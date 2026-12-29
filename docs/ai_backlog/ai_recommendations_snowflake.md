# Snowflake AI recommendations

[Back to the backlog](README.md)

**Last reviewed:** 2026-12-23

<a id="snow-01"></a>
## SNOW-01: Restrict AI functions to approved roles

- **Status:** Idea
- **Value:** High
- **Effort:** Low
- **Problem:** Anyone with access can run AI functions, which risks uncontrolled spend and data exposure.
- **Recommendation:** Remove default access from the `PUBLIC` role and grant `USE AI FUNCTIONS` to named roles only.
- **Depends on:** An audit of who uses AI functions today, so nothing breaks.
- **First step:** Check current grants and the last 90 days of AI function usage.
- **Done when:** Only approved roles can call AI functions, and spend is monitored.

<a id="snow-02"></a>
## SNOW-02: Classify free text

- **Status:** Idea
- **Value:** Medium
- **Effort:** Medium
- **Problem:** Keyword rules for categorising text are brittle and need upkeep.
- **Recommendation:** Use `AI_CLASSIFY` on free text such as support tickets or merchant notes.
- **Depends on:** SNOW-01 and a named use case with an owner.
- **First step:** Label a sample of about 200 records by hand to measure accuracy against.
- **Done when:** It beats the existing rules on the labelled sample at an agreed cost.

<a id="snow-03"></a>
## SNOW-03: Mask personal data in free text

- **Status:** Idea
- **Value:** High
- **Effort:** Medium
- **Problem:** Free-text columns may hold personal data, so they can't be shared safely.
- **Recommendation:** Use `AI_REDACT` to create a masked copy for wider use.
- **Depends on:** SNOW-01 and security sign-off.
- **First step:** Test it on synthetic records containing known personal data, and count what it misses.
- **Done when:** Security accepts the measured miss rate. Do not treat it as the only control.
