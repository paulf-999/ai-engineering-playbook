# 🔀 2. Baseline and target architecture

**Purpose:** describe how things work today, how they should work after the change, and the gap between them, in four layers. (TOGAF: Phases B, C and D, the Business, Information Systems and Technology Architectures.)

[Back to the overview](README.md) · Previous: [1. Architecture vision](01_architecture_vision.md) · Next: [3. Migration planning](03_migration_planning.md)

## 📌 Summary

Fill this in once the section below is done.

- 🕳️ **Biggest gap:** {{biggest_gap}}
- 🔄 **Layers that change most:** {{layers_changing}}
- 🟰 **Layers that stay the same:** {{layers_unchanged}}

## 🔀 BASELINE_TARGET: Today, target and gap

(TOGAF: baseline, target and gap analysis.) For each layer, write how it works today (the baseline), how it should work (the target), and what has to change to get there (the gap). Write "no change" where a layer stays as it is. In the data layer, name the reports and teams that use the data downstream.

| Layer | Today | Target | Gap |
|---|---|---|---|
| 🏢 Business | {{baseline}} | {{target}} | {{gap}} |
| 🗄️ Data | {{baseline}} | {{target}} | {{gap}} |
| 🖥️ Applications | {{baseline}} | {{target}} | {{gap}} |
| ⚙️ Technology | {{baseline}} | {{target}} | {{gap}} |

<details>
<summary>What each layer covers</summary>

| Layer | Covers | Example |
|---|---|---|
| 🏢 Business | Processes, teams and the decisions they make | Finance closes the month using a daily sales report |
| 🗄️ Data | Datasets, their owners, quality, who uses them and how they flow | Sales data lands in the warehouse each night and feeds the finance dashboard |
| 🖥️ Applications | The tools and services people and pipelines use | A scheduler runs the nightly sales pipeline |
| ⚙️ Technology | Infrastructure, platforms and hosting | The scheduler runs on a managed cloud service |

</details>
