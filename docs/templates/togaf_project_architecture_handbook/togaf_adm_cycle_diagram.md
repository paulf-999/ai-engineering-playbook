# 🗺️ TOGAF cycle diagram

**Purpose:** shows how the phases of TOGAF's cycle (the Architecture Development Method, or ADM) map to the handbook's pages.

[Back to the overview](README.md)

Each group is a page, and each box inside it is one of TOGAF's phases, with its letter in brackets. Requirements management runs throughout, alongside every page.

```mermaid
flowchart LR
  subgraph S1["1. Architecture vision"]
    P["Ground rules<br/>(Preliminary)"] --> A["Vision<br/>(A)"]
  end
  subgraph S2["2. Baseline and target architecture"]
    B["Business<br/>(B)"] --> C["Data and applications<br/>(C)"] --> D["Technology<br/>(D)"]
  end
  subgraph S3["3. Migration planning"]
    E["Options<br/>(E)"] --> F["Migration plan<br/>(F)"]
  end
  subgraph S4["4. Implementation governance"]
    G["Delivery checks<br/>(G)"] --> H["Change control<br/>(H)"]
  end
  A --> B
  D --> E
  F --> G
  H -. next change .-> A
  R(("5. Requirements management<br/>(throughout)"))
```
