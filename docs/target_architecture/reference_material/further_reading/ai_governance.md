# 🏛️ AI Governance Laws and Standards

**Purpose:** the key points of four EU laws and two voluntary frameworks, and what to consider because of them, for teams deciding how to govern an AI coding assistant such as Claude Code.

> [!IMPORTANT]
> This is a reading summary, not legal advice, and this repo doesn't claim to comply with any of these. Check what applies to you with your legal or compliance team.

## 📋 At a Glance

| Source | What it is | Who it applies to | Status |
|---|---|---|---|
| 🤖 [EU AI Act](#-eu-ai-act) | Rules for AI, strictest for high-risk uses | Those who supply AI, or use it at work, in the EU, or whose AI's output is used there | Law |
| 🔏 [GDPR](#-gdpr) | Rules for handling personal data | Organisations in the EU, or offering goods or services to people there or monitoring them | Law |
| 🛡️ [NIS2](#️-nis2) | Cybersecurity rules for critical sectors | Mostly medium and large organisations in 18 sectors, such as energy and health | Law, through each country's own version |
| 🏦 [DORA](#-dora) | Technology resilience rules for finance | Financial firms, such as banks and insurers, and their technology suppliers | Law |
| 📜 [ISO/IEC 42001](#-isoiec-42001) | A standard for managing AI across an organisation | Any organisation that provides or uses AI | Voluntary |
| 🧭 [NIST AI RMF](#-nist-ai-rmf) | A US framework for managing AI risks | Any organisation that builds or uses AI | Voluntary |

Each section's **For AI Coding** line is this repo's own reading, as none of the official pages read sets rules for AI coding assistants specifically.

## 🤔 What to Consider

Work through these before your team relies on an AI coding assistant. The actions are this repo's suggestions, and the first question decides which are duties for you and which are good practice:

| Ask yourself | What to do | Prompted by |
|---|---|---|
| ⚖️ **Which of these apply to us?** | Check your sector, size and links to the EU with your legal team | All six |
| 🔏 **Could personal data reach the assistant?** | Keep customer records out of prompts, logs and test files, and block the assistant from files that hold them | GDPR (Art. 5) |
| 🤝 **Have we vetted the supplier?** | Check the contract, where your data is held and how it's protected | GDPR (Art. 28), NIS2 (Art. 21), DORA (Arts. 28 and 30) |
| 🎓 **Do people know its limits?** | Give staff short guidance on risks such as made-up answers, and note who has had it | EU AI Act (Art. 4) |
| ✅ **Who approves AI-written changes?** | Test every change, and have someone other than its author approve it | DORA (Art. 9, and Art. 17 of its technical standards) |
| 🛑 **Who can switch it off?** | Name one person with the access and authority to do it quickly | NIST (Manage 2.4) |
| 🚦 **Are we using it for anything riskier?** | Get advice before using it to evaluate staff or handle sensitive personal data | EU AI Act (Annex III), GDPR (Art. 35) |
| 🚨 **What if it leaks data or causes an incident?** | Agree who reports it, as the first deadline can be a few hours | DORA (Art. 19), NIS2 (Art. 23), GDPR (Art. 33) |

For change approval, access limits and a named owner, see the [AI guardrails guide](../../../guides/claude/ai_guardrails.md). The sections below cover each source's main points.

## 🤖 EU AI Act

- 🎓 **AI Literacy:** organisations that supply AI, or use it at work, must support their staff's understanding of it, whatever the risk level (Art. 4).
- 🗓️ **Later Dates for High-Risk AI:** a 2026 amendment moved these rules to 2 December 2027, or 2 August 2028 for AI in regulated products (Art. 113).
- 👤 **Human Oversight:** people must be able to oversee, override and stop a high-risk system (Art. 14), and those assigned need the competence, training and authority (Art. 26).
- 🧾 **Logs:** organisations using high-risk AI must keep the logs they control for at least six months (Art. 26).

**For AI Coding:** the literacy duty applies now. Coding assistants aren't on the Act's high-risk list, so the oversight and log rules are good practice rather than duties. Using one to evaluate staff could change that.

**Source:** the Commission's [AI Act overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) and [article-by-article text](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113), read 2027-01-01.

## 🔏 GDPR

- ✂️ **Use Less Data:** personal data must be "limited to what is necessary", and you must be able to show you comply (Art. 5).
- 🤝 **Vet Suppliers:** a supplier handling personal data for you needs a contract, and acts on your documented instructions unless the law requires otherwise (Art. 28).
- 🔐 **Match Security to Risk:** protection must suit the risk to people (Art. 32).
- ⏱️ **Report Breaches:** tell the regulator without undue delay, and within 72 hours where feasible, unless a risk to people is unlikely (Art. 33).
- 🔎 **Assess High-Risk Uses First:** do an impact assessment before any processing likely to put people at high risk (Art. 35).

**For AI Coding:** it applies once personal data reaches the assistant, such as customer records in a prompt, log or test file.

**Source:** the [GDPR's official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), read 2027-01-01. A [2026 amendment](https://eur-lex.europa.eu/eli/reg/2026/2835/oj/eng), due in force later in January 2027, doesn't change these articles.

## 🛡️ NIS2

- 🧑‍💼 **Leaders Are Accountable:** management must approve and oversee security measures, and can be held liable (Art. 20).
- 🧱 **Secure Development:** security must cover how systems are bought, built and maintained, including handling vulnerabilities (Art. 21).
- 🔗 **Suppliers Count:** organisations must weigh their suppliers' security, including how they develop software (Art. 21).
- ⏱️ **Report Serious Incidents:** warn the authorities within 24 hours, give details within 72 hours, and report in full within a month of that (Art. 23).

**For AI Coding:** its articles don't mention AI. In an organisation it covers, AI-written code needs the same security controls as any other code.

**Source:** the [NIS2 Directive's official text](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng), read 2027-01-01. Check your country's version, which wasn't reviewed here.

## 🏦 DORA

This is the EU's Digital Operational Resilience Act. It's unrelated to the DORA research programme on software delivery, which this repo [covers separately](../core/dora_ai_capabilities.md).

- 🧑‍💼 **Leaders Are Accountable:** management bears "ultimate responsibility" for technology risk (Art. 5).
- 🚧 **Control Every Change:** changes must be "recorded, tested, assessed, approved, implemented and verified" (Art. 9).
  - **Separate Approval:** in most firms, whoever approves a change must be independent of those who request or make it ([technical standards](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1774), Art. 17).
- 🧪 **Test Every Year:** most firms must test the systems behind critical or important functions at least yearly (Art. 24).
- ⏱️ **Report Major Incidents:** the first report is due within 4 hours of classing an incident as major, and 24 hours of becoming aware of it ([reporting standards](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R0301)).
- 🤝 **Outsourcing Keeps Responsibility:** a firm stays "fully responsible" when a supplier provides the technology (Art. 28).

**For AI Coding:** in most firms it covers, AI-written code goes through the same testing and independent approval as any other change. Some small firms follow simpler rules (Art. 16).

**Source:** [DORA's official text](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng), read 2027-01-01.

## 📜 ISO/IEC 42001

The full standard is paid and wasn't read, so this summary paraphrases public pages from its co-publisher and two UK bodies.

- 👥 **Users Count Too:** it covers organisations that only use AI, of any size, as well as those that build it.
- 🔁 **A System, Not a One-Off:** it asks an organisation to set up, run and keep improving how it manages AI.
- 🏅 **Certification Is Separate:** independent bodies certify organisations, and in the UK an accreditation body, UKAS, checks those certifiers.

**For AI Coding:** a team can borrow the habit of reviewing and improving its AI controls, but that doesn't make it certified.

**Source:** the [IEC's listing](https://webstore.iec.ch/en/publication/90574), [UKAS's first accreditation for AI management systems](https://www.ukas.com/resources/latest-news/ukas-grants-first-aims-accreditation/) and [BSI's listing](https://knowledge.bsigroup.com/products/information-technology-artificial-intelligence-management-system-1), read 2027-01-01.

## 🧭 NIST AI RMF

This is version 1.0 of the AI Risk Management Framework, from the US National Institute of Standards and Technology (NIST).

- 🧩 **Four Functions:** Govern, Map, Measure and Manage, which NIST says aren't a checklist.
- 👤 **Clear Roles:** responsibilities for AI risk are documented and clear to everyone (Govern 2.1).
- 👀 **Human Oversight:** how people oversee AI is defined, assessed and documented (Map 3.5).
- 🛑 **Ability to Stop:** someone is responsible for switching off AI that isn't working as intended, and has the means to (Manage 2.4).
- 🔎 **Review Generated Code:** its [Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) suggests reviewing AI-generated code for risks (MS-2.6-004).

**For AI Coding:** a named owner, human review of PRs and a quick way to switch the assistant off all fit these points.

**Source:** [NIST's framework page](https://www.nist.gov/itl/ai-risk-management-framework) and [version 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), read 2027-01-01. A draft 2.0, renamed the Super Intelligence Risk Management Framework, is open for comment until 8 February 2027.
