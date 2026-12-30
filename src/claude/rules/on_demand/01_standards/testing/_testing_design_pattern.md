# 🏗️ Test Design Pattern

**Purpose:** Establish a standard pattern for writing tests that validate intended behaviour and communicate goals clearly.

---

## 🪜 4-Step Pattern

When writing a test for a new feature, follow this pattern:

### 1️⃣ **State the Goal**

**What:** One sentence describing what this test validates.

✅ **Good Example:**

```text
"Validates that new hooks inject context without blocking execution."
```

❌ **Bad Example:**

```text
"Tests the hook."
```

**Why:** Goal statement makes test purpose clear to future readers. Without it, a failing test is a mystery.

---

### 2️⃣ **Test Intended Behaviour**

**What:** Validate that the feature does what you intended, not just that "the code runs."

✅ **Good Example:**

```text
"Verify the `git show` permission reduces prompts on common git operations."
```

❌ **Bad Example:**

```text
"Ensure `git show` is in the allowlist."
```

**Why:** Testing intended behaviour prevents false confidence. A permission in an allowlist means nothing if it doesn't reduce prompts.

---

### 3️⃣ **Use Assertion Messages**

**What:** When a test fails, the message should explain what went wrong and how to fix it.

✅ **Good Example:**

```python
assert cost < 500, f"Settings context cost too high: {cost} tokens (target: <500)"
```

❌ **Bad Example:**

```python
assert cost < 500
```

**Why:** a message says what went wrong, so a failure is quicker to diagnose than a bare `AssertionError`.

---

### 4️⃣ **Spot-Check Critical Cases**

**What:** Don't test everything. Test the invariants that matter.

✅ **Good Example:**

```text
Spot-check 3 to 5 representative inputs for the expected behaviour.
```

❌ **Bad Example:**

```text
Test every conceivable code path (over-engineered).
```

**Why:** Over-testing creates brittle tests that break on unrelated changes. Spot-checking catches real issues with less maintenance.

- 🔎 **Pattern Tests:** for a pattern that matches text, such as a regex that hides passwords, test text it must match and ordinary text it must ignore.

## 📞 Called By

This rule is invoked by [`rules/on_demand/01_standards/testing.md`](../testing.md), before writing a new test.
