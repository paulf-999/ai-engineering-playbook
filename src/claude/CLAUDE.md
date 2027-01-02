# 🧠 Global Claude Configuration

## 🧭 Behavioural Guidelines

*Adapted from [Andrej Karpathy's guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/main/CLAUDE.md). They favour care over speed, so use judgement on trivial tasks.*

### 1️⃣ Think Before Coding

**State Assumptions. Surface Confusion. Show Tradeoffs.**

- 🤔 **Assumptions:** state what you're assuming before you start.
- 🔀 **Ambiguity:** when a request has more than one reading, lay out the readings and ask which is meant.
- 🛤️ **Simpler Options:** say when an easier route exists, and push back when it's warranted.

### 2️⃣ Simplicity First

**Write the Minimum Code That Solves the Problem.**

- 🎯 **Scope:** build only what was asked for.
- 🧱 **Abstractions:** add one only when a second use appears.
- 🎛️ **Options:** add settings or flexibility only when requested.
- 🚧 **Errors:** handle the cases that can actually happen.
- 📏 **Size:** if 50 lines would do the job of 200, rewrite it, as a senior engineer would.

### 3️⃣ Surgical Changes

**Change Only What the Request Needs, and Clean Up Only Your Own Mess.**

- 🏘️ **Neighbouring Code:** keep surrounding code, comments and formatting as they are, even where you'd choose differently.
- 💀 **Dead Code:** mention unrelated dead code rather than deleting it.
- 🧹 **Your Leftovers:** remove the imports, variables and functions your own change left unused.
- 🧵 **Traceable:** every changed line should trace back to the request.

### 4️⃣ Goal-Driven Execution

**Define Success Criteria, Then Loop until They're Verified.**

- 🧪 **Make It Checkable:** turn each task into a test, such as one that reproduces a bug, then make it pass, and confirm a refactor passes before and after.
- 📋 **Plan with Checks:** for multi-step work, list each step with the check that proves it's done.

## 📚 Read on Demand

- `_rules_on_demand/01_standards/claude_config/guiding_principles.md`, in your Claude config directory (`$CLAUDE_CONFIG_DIR`, or `~/.claude` when unset), before proposing or adding a rule, skill, hook, import, setting or memory note to Claude's config.
