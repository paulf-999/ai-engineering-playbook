# 🧠 AI-Ready Data Platform

**Purpose:** a one-page strategy for data platform engineers who want to make their platform AI-ready. **AI-ready** means people and AI agents can find, understand, trust and safely use the data without asking the platform team. The page covers five principles, [what to put off](#-not-yet) and the [first steps](#-first-steps), whichever tools you use.

**Most Important Principle:** put context and trust before tooling. A person may notice an odd table or ask a colleague, while an agent is more likely to give a confident wrong answer.

For letting agents change the platform itself, see the [AI-operable data platform](ai_operable_data_platform.md).

## 🧭 Five Principles

| Principle | What to Do | Why |
|---|---|---|
| 🎯 [Use Cases First](#-use-cases-first) | Let two or three real needs set the roadmap | You only buy tools that a use case needs |
| 📚 [Context as a Product](#-context-as-a-product) | Maintain the information that explains your data | Agents won't stop to ask what a table means |
| 🥇 [Certified Datasets](#-certified-datasets) | Certify a small, important set and show its quality | A few trusted datasets beat thin coverage of everything |
| 🔐 [Governed Agents](#-governed-agents) | Treat each agent as a user, with its own identity and limits | Agents can out-query people, and be misled by what they read |
| 🔄 [Built for Change](#-built-for-change) | Keep interfaces reusable, models swappable and outputs tested | Models will change faster than your data |

### 🎯 Use Cases First

- 🔍 **Real Needs:** pick two or three, such as searching documents.
- 📏 **Business Measure:** agree one for each before building, such as hours saved or questions answered correctly.

### 📚 Context as a Product

- 🧾 **What to Keep:** descriptions, owners and lineage for each dataset.
- 🧮 **Metrics:** one agreed definition each.

### 🥇 Certified Datasets

- 📜 **Visible Quality:** give the certified set data contracts, freshness targets and checks, and show their status.
- 📄 **Documents:** add unstructured data only where a use case needs it, under the same ownership and access rules.

### 🔐 Governed Agents

- 🪪 **Identity:** give each agent its own, with least-privilege access and an audit trail.
- 👤 **User Permissions:** when an agent acts for someone, apply that person's permissions.
- 👀 **Read-Only First:** start with read-only access, and hold back [actions that are hard to undo](#-not-yet).
- 🛡️ **Untrusted Content:** treat whatever an agent retrieves as untrusted, since it can hide instructions.
- 💷 **Cost Limits:** set limits early, and track which agent spends what.

### 🔄 Built for Change

- 🔌 **Reusable Interfaces:** offer governed ones, such as APIs, a semantic layer or Model Context Protocol (MCP) servers, rather than one-off integrations.
- 🤖 **Swappable Models:** make them easy to replace.
- 🧪 **Tested Outputs:** check AI answers against fixed questions with known answers, as you'd test code.
- 👥 **Platform Team First:** use AI in your own engineering early, backed by guardrails, tests and reviews.

## ⏳ Not Yet

| Put Off | Until |
|---|---|
| 🧰 Buying a vector database or agent framework | A use case needs it |
| ⚠️ Letting agents take hard-to-undo actions on their own | No end date: a person approves each one |
| 🌍 Covering every domain | One domain is proven, so you can repeat its pattern |

## 👣 First Steps

Once you've agreed your use cases and how to measure them:

1. **Test an Agent on One Domain:** give it 20 real business questions. Sort its failures into missing context, poor quality, access or tooling, and use them as your backlog.
2. **Score Your Important Datasets:** rate each one for ownership, documentation, quality, access and freshness.
