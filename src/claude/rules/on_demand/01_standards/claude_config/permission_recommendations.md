# 🔐 Permission Recommendations

**Purpose:** how to recommend Claude Code permissions, such as a `settings.json` allowlist, with the least access needed.

- ✅ **Auto-Allow Read-Only Commands:** commands that only read, such as `git status`, `git diff` and `grep`, are safe to allow.
- 🚫 **Gate Writes:** keep commands that change state, such as `rm` or `git reset --hard`, behind a prompt, but not `git push` to a branch that server-side rules already protect, since a prompt there stalls unattended loops.
- 🎯 **No Wildcards for Destructive Tools:** list specific safe subcommands, such as `Bash(git log:*)`, rather than `Bash(git:*)`.
- 📝 **Say Why:** explain what each recommended permission unblocks and why it's safe.

## 📞 Called By

This rule is invoked by [`rules/always_on/01_standards/security.md`](../../../always_on/01_standards/security.md), before recommending a permission or allowlist change.
