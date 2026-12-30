# 🧭 AI Engineering Playbook

[![CI](https://github.com/paulf-999/ai-engineering-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/paulf-999/ai-engineering-playbook/actions/workflows/ci.yml)
[![Ruff](https://img.shields.io/badge/linting-ruff-blue?logo=python\&logoColor=white)](https://docs.astral.sh/ruff/)

A ready-made Claude Code setup that gives your whole team the same standards, whether they're new to Claude Code or experienced. Install it with one command (`make install`).

It's built around three ideas:

- 🛡️ **AI Guardrails:** [checks, rules and team habits](docs/guides/claude/ai_guardrails.md) keep AI-written code easy to review and maintain.
- 🔄 **AI-SDLC:** Claude builds once you approve its [intent, spec and plan](src/claude/rules/always_on/01_standards/ai_sdlc_workflow.md), as in Anthropic's [lifecycle course](https://academy.claude.com/courses/ai-native-sdlc-playbook).
- ⚡ **Selective Context Loading:** Claude reads [only the instructions a task needs](src/claude/rules/README.md), so it stays fast and focused.

For details, see the [implementation overview](docs/target_architecture/implementation_overview.md).

---

## 🪄 Getting Started

The [getting-started guide](docs/guides/getting_started.md) covers which install to choose, what installing changes and a first prompt to try.

1. Clone the repository:

   ```bash
   git clone https://github.com/paulf-999/ai-engineering-playbook.git
   cd ai-engineering-playbook
   ```

2. Run `make install` for every project, or `make install PROJECT=<path to repo>` for just one repo.

---

## 🗺️ What's in This Repo

Everything you install is in [`src/claude/`](src/claude/). The rest of the repo explains and maintains it.

---

## 📝 Contributing

Before raising a PR, read the [contributing guidelines](.github/CONTRIBUTING.md), which cover setup, branches, commit messages and PRs.
