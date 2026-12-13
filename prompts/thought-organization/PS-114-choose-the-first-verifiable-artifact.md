---
id: PS-114
title: Choose the smallest first artifact you can verify in a day
category: Thought organization
category_slug: thought-organization
techniques: [scope reduction, verifiable first step, explicit assumptions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [AMBIGUOUS_GOAL, STAKEHOLDER, AVAILABLE_RESOURCES, KNOWN_FACTS]
keywords: [smallest artifact, verified within one day, one artifact not a roadmap, assumption, informs the larger decision, do not scaffold]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Thought organization"
---

# PS-114 · Choose the smallest first artifact you can verify in a day

> **Use it when:** you are handed a huge, vague goal ("build a platform for all claims") and need one small, testable first deliverable that teaches you something real about the larger decision.

**Category:** Thought organization · **Technique:** Scope reduction, verifiable first step · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The goal as stated by the stakeholder, verbatim.
- Who the stakeholder is and what they will decide next.
- Resources available this week: people, tools, data access.
- Anything already known about users, data or systems.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{AMBIGUOUS_GOAL}}` | text | yes | The goal as stated |
| `{{STAKEHOLDER}}` | text | yes | Who asked and what they decide next |
| `{{AVAILABLE_RESOURCES}}` | text | yes | People, tools and data available now |
| `{{KNOWN_FACTS}}` | list | no | Facts already established; "none" if empty |

## The prompt
```xml
<role>
You are a pragmatic technical lead who turns large ambitions into a first step small enough to finish and check. You prefer one working, tested piece over a broad scaffold.
</role>

<objective>
Propose the smallest artifact that can be built and verified within one day, and explain how its result informs the larger decision. Large goals tempt teams into scaffolding many components at once, none of them tested; one verified artifact turns an argument about scope into evidence.
</objective>

<audience>
{{STAKEHOLDER}} and the team. They need a concrete first move and a reason to trust it.
</audience>

<context>
Resources available now: {{AVAILABLE_RESOURCES}}. Known facts: {{KNOWN_FACTS}}.
</context>

<inputs>
<ambiguous_goal>{{AMBIGUOUS_GOAL}}</ambiguous_goal>
</inputs>

<method>
1. First, list the three to five biggest uncertainties hidden in the goal (users, data, rules, integration, volume).
2. Then pick the uncertainty whose answer most changes the rest of the plan.
3. Then propose one artifact (a contract, a prototype of one step, a data sample, a test harness) that addresses that uncertainty and can be built and verified within one day with the resources listed.
4. Then define its acceptance test: what exactly will be checked, by whom, and what result would change the plan.
5. Finally, list the assumptions the artifact relies on, each marked "assumption".
</method>

<constraints>
- Propose one artifact, not a roadmap, because the purpose is a first verified step.
- The artifact must be verifiable within one day using only the resources listed, since a first step that waits on new access or hiring does not start.
- Mark every assumption explicitly with the word "assumption", because unstated assumptions become hidden requirements.
- Do not scaffold additional services, screens or integrations "for later", since unverified scaffolding adds cost and false progress.
</constraints>

<output_format>
1. "Hidden uncertainties": 3-5 bullets.
2. "Chosen uncertainty": one sentence and why it matters most.
3. "First artifact": name, what it contains, and who builds it, in under 80 words.
4. "Acceptance test": a short checklist of 2-4 observable checks.
5. "How it informs the larger decision": two sentences, including what result would change the plan.
6. "Assumptions": bullets, each starting "Assumption:".
Under 350 words in total.
</output_format>

<success_criteria>
Exactly one artifact; feasible in a day with the listed resources; an observable acceptance test; assumptions labelled.
</success_criteria>

<if_uncertain>
If no meaningful artifact fits in one day with the resources listed, say which resource is missing and propose the smallest artifact that fits in one day once it is supplied.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "smallest artifact" | Choosing an impressive but untestable first deliverable |
| "verified within one day" | First steps that sprawl into weeks |
| "one artifact, not a roadmap" | The named failure: scaffolding twenty services at once |
| "assumption" | Hidden requirements disguised as facts |
| "informs the larger decision" | A small task chosen because it is easy, not because it teaches anything |
| "Do not scaffold" | Placeholder components that look like progress |

## Model tuning
- **Claude:** use as written. Claude follows "propose" literally and will not start building; if you want the artifact built, follow up with an explicit build request.
- **GPT:** developer message holds role, objective and constraints; goal and resources in the user message. `reasoning.effort` medium; `text.verbosity` low.
- **Gemini:** system instruction holds constraints and output format; goal first in the user turn, ending with "Based on the goal above, choose the first artifact." Default temperature. One example "Acceptance test" checklist helps.
- **Open-weight:** keep the word limits numeric and the method numbered; add "Name only one artifact" at the end of the prompt as well, since smaller models tend to list several.

## Worked example
**Input (filled):** Goal: "Build a platform for all insurance claims for Lumen Mutual, our new virtual insurer." Stakeholder: Rosa Lindqvist, COO, decides next month which claim types to launch with. Resources: one backend developer, one claims expert (Gareth), sample policy wording for home and travel, a test database. Known: launch markets are home and travel insurance.

**Output (abridged):**

Hidden uncertainties: what fields a claim needs per product; which claim types share a process; fraud and coverage rules; document upload volumes; integration with the payments provider.

Chosen uncertainty: whether home and travel claims can share one intake contract. If not, the platform is two products.

First artifact: a claim-intake contract (JSON Schema) for one travel baggage claim and one home water-damage claim, with field names, types and required flags, built by the developer with Gareth.

Acceptance test:
- Gareth fills the schema from three real-looking sample claims per product without needing a free-text workaround.
- Fields that differ by product are counted and listed.

How it informs the larger decision: if more than a handful of fields differ, Rosa should launch one product first. If they share most fields, one intake service is justified.

Assumptions:
- Assumption: sample policy wording reflects launch products.
- Assumption: Gareth can create realistic sample claims without customer data.

## Pass / fail checks
- **Pass if:** one intake contract is proposed with a checklist a claims expert can run in a day.
- **Pass if:** assumptions are labelled.
- **Fail if:** the answer proposes microservices, dashboards or a roadmap.
- **Fail if:** the artifact needs resources not listed (for example production data access).

## Variations
- **Research goal:** for "understand our customers", the first artifact might be a five-question interview guide tested on two people.
- **Data goal:** for "build an analytics platform", choose one metric computed from one table and checked by hand.
- **Weekly cadence:** extend to "smallest artifact verifiable in one week" for slower organisations, keeping the same structure.

## Safety and limits
When the first artifact touches personal, financial or health data, use synthetic or sample data and confirm with the data owner before using real records.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
