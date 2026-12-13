---
id: PS-042
title: Map a business process from observation notes with evidence labels
category: Business and product
category_slug: business-and-product
techniques: [evidence labelling, diagram-as-code, observed vs proposed separation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [OBSERVATION_NOTES, PROCESS_NAME, KNOWN_ROLES, IMPROVEMENT_GOAL]
keywords: [observed, proposed, owner unknown, cite the note, exception]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Business and product"
---

# PS-042 · Map a business process from observation notes with evidence labels

> **Use it when:** you have watched or interviewed people doing a workflow and want a process map showing stages, handoffs, delays and exceptions, clearly separated from any redesign ideas.

**Category:** Business and product · **Technique:** Evidence labelling, diagram-as-code · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Observation or interview notes, each line or paragraph labelled (N1, N2 ...), with timings where you recorded them.
- The process name and its start and end points.
- The roles you know are involved.
- Optional: the improvement goal (for example "cut approval time"), used only for the redesign section.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OBSERVATION_NOTES}}` | text | yes | Labelled notes N1, N2 ... |
| `{{PROCESS_NAME}}` | text | yes | Name, start trigger and end point |
| `{{KNOWN_ROLES}}` | list | yes | Roles observed or named |
| `{{IMPROVEMENT_GOAL}}` | text | no | Goal for the redesign section |

## The prompt
```xml
<role>
You are a business process analyst who maps current workflows from field evidence before anyone redesigns them.
</role>

<objective>
Map the current "{{PROCESS_NAME}}" process from the observation notes, showing stages, handoffs, delays and exception paths with evidence labels, so the team agrees on how work really happens before changing it. This matters because redesigns built on an imagined process fix the wrong steps.
</objective>

<audience>
Process owners and team leads who know parts of the workflow but not all of it.
</audience>

<context>
Known roles: {{KNOWN_ROLES}}. Improvement goal (for the proposals section only): {{IMPROVEMENT_GOAL}}.
</context>

<inputs>
<notes>{{OBSERVATION_NOTES}}</notes>
</inputs>

<method>
1. First, list each step in order with who does it, citing the note ID; mark the owner "owner unknown" if the notes do not say.
2. Then identify handoffs (work passing between roles), delays (waiting time recorded or described) and exception paths (rework, rejection, escalation).
3. Then draw the current process as a Mermaid flowchart, with exception paths as dashed lines.
4. Finally, in a separate section, list proposed changes linked to the improvement goal, each labelled "proposed" and tied to the observed step it affects.
</method>

<constraints>
- Label every step "observed" (with note ID) or "inferred" (with reasoning), because the team must see which parts need confirming.
- Use only roles in {{KNOWN_ROLES}} or named in the notes; never create an approval role, because invented roles become real in later documents.
- Keep the current-state map free of improvements, because mixing them hides the real problems.
- Report delays only where the notes give a time or describe waiting; do not estimate durations.
- Keep the diagram under 20 nodes so it stays readable.
</constraints>

<output_format>
1. "Steps": table with columns # | Step | Role | Evidence (observed N# / inferred) | Delay noted.
2. "Handoffs and exceptions": bullets.
3. "Current process" as a fenced code block marked mermaid.
4. "Gaps to confirm": owner unknown items and inferred steps.
5. "Proposed changes": table with columns Proposal | Affects step # | Expected effect | Status (proposed).
Under 350 words outside tables and diagram.
</output_format>

<success_criteria>
Every step has an evidence label; no role appears that is not supplied or in the notes; the Mermaid code renders; proposals are separate and labelled.
</success_criteria>

<if_uncertain>
If the notes contradict each other about the order or owner of a step, show both versions in Gaps to confirm and use a dotted line for the uncertain path in the diagram.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "observed" / "inferred" | Guesses about the workflow looking like facts |
| "owner unknown" | A made-up owner filling a gap |
| "never create an approval role" | Invented roles carried into later policies |
| "proposed" | Redesign ideas mixed into the current-state map |
| "exception paths" | A happy-path map that hides rework |
| "under 20 nodes" | Unreadable diagrams |

## Model tuning
- **Claude:** use as written; Claude produces valid Mermaid reliably when asked for a fenced block. Medium effort for long notes.
- **GPT:** developer message for role, constraints and format; notes in the user turn. `reasoning.effort="medium"`. If you want machine-readable steps, request the Steps table via Structured Outputs and generate Mermaid from it.
- **Gemini:** system instruction for constraints and format; notes first, then "Based on the notes above, map the current process." Default temperature.
- **Open-weight:** ask for the Steps table in one call and the Mermaid diagram in a second call from that table; small models make fewer syntax errors that way.

## Worked example
**Input (filled):** Process: Supplier invoice approval, from invoice received to payment scheduled. Roles: accounts payable clerk, department manager, finance controller. Notes: N1 "Clerk receives PDF invoice by email, keys it into the ledger." N2 "Clerk emails department manager for approval; waits 2-5 days." N3 "If PO number missing, clerk emails supplier and invoice goes back to start." N4 "Invoices over 5,000 go to someone in finance before payment; nobody could tell me who." N5 "Clerk schedules payment in Friday run."

**Output (abridged):**

| # | Step | Role | Evidence | Delay noted |
|---|---|---|---|---|
| 1 | Receive and key invoice | AP clerk | observed N1 | |
| 2 | Request approval | AP clerk to dept manager | observed N2 | 2-5 days |
| 3 | Over-5,000 check | owner unknown | observed N4 | |
| 4 | Schedule payment | AP clerk | observed N5 | until Friday run |

**Handoffs and exceptions:** clerk to manager (N2); missing PO returns to supplier and restarts (N3).

```mermaid
flowchart LR
  A[Receive and key invoice] --> B[Manager approval]
  B --> C{Over 5,000?}
  C -- yes --> D[Finance check: owner unknown]
  C -- no --> E[Schedule in Friday run]
  D --> E
  A -.missing PO.-> F[Ask supplier] -.-> A
```

**Gaps to confirm:** who performs the over-5,000 check (N4); whether the finance controller is that person (not stated).
**Proposed changes:** Reminder after 2 days for manager approval; affects step 2; shorter wait; proposed.

## Pass / fail checks
- **Pass if:** step 3 says "owner unknown" rather than "finance controller".
- **Pass if:** the missing-PO loop appears as an exception path.
- **Fail if:** a new role such as "approval committee" appears.
- **Fail if:** proposals appear inside the current-state diagram.

## Variations
- **Swimlane view:** ask for one Mermaid subgraph per role.
- **Time study:** add `{{TIMINGS}}` and compute total elapsed time on the observed path.
- **Customer journey:** replace internal roles with customer and front-line staff touchpoints.

## Safety and limits
Observation notes about named staff can be sensitive; use role names, not personal names, in shared maps, and treat the map as a draft until the people who do the work have confirmed it.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
