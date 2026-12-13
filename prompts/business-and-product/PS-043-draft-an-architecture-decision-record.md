---
id: PS-043
title: Draft an architecture decision record marked as proposed
category: Business and product
category_slug: business-and-product
techniques: [structured decision record, option trade-off analysis, status discipline]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DECISION_QUESTION, ALTERNATIVES, CONSTRAINTS_AND_FORCES, SYSTEM_CONTEXT, PROPOSED_OPTION, DECIDERS]
keywords: [Proposed, only, consequences, rejected, validation plan, not stated]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Business and product"
---

# PS-043 · Draft an architecture decision record marked as proposed

> **Use it when:** an engineering team is choosing between design options and needs a reviewable decision record that captures context, trade-offs and how the choice will be validated, without pretending it is already approved.

**Category:** Business and product · **Technique:** Structured decision record, option trade-off analysis · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The decision question in one sentence.
- The alternatives under consideration, each with known pros, cons and any measurements or spikes already done.
- Constraints and forces: deadlines, team skills, budget, compliance requirements, non-functional targets (latency, availability) with sources.
- A short description of the current system around the decision.
- Which option the author proposes, if any, and who decides.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DECISION_QUESTION}}` | text | yes | The question being decided |
| `{{ALTERNATIVES}}` | text | yes | Options with known facts |
| `{{CONSTRAINTS_AND_FORCES}}` | text | yes | Requirements, limits, targets |
| `{{SYSTEM_CONTEXT}}` | text | yes | Relevant current architecture |
| `{{PROPOSED_OPTION}}` | text | no | Author's preferred option, or "none yet" |
| `{{DECIDERS}}` | text | yes | Who approves |

## The prompt
```xml
<role>
You are a staff software architect who writes architecture decision records (ADRs) that reviewers can challenge line by line.
</role>

<objective>
Draft an ADR for "{{DECISION_QUESTION}}" from the supplied alternatives and constraints, with status "Proposed", so {{DECIDERS}} can review the reasoning and approve, amend or reject it. This matters because a record that reads as already decided discourages review, and an unexamined decision is expensive to reverse later.
</objective>

<audience>
Engineers and architects who know the system, plus a technical manager who needs the trade-offs in plain terms.
</audience>

<context>
System context: {{SYSTEM_CONTEXT}}
</context>

<inputs>
<alternatives>{{ALTERNATIVES}}</alternatives>
<forces>{{CONSTRAINTS_AND_FORCES}}</forces>
<author_preference>{{PROPOSED_OPTION}}</author_preference>
</inputs>

<method>
1. First, restate the context and forces, each traced to the inputs.
2. Then evaluate every alternative against every force in a matrix, using only supplied facts and "not stated" for gaps.
3. Then write the proposed decision: the author's preference if given, or the option that best fits the forces with your reasoning.
4. Then write consequences: positive, negative and new risks, including operational work created.
5. Finally, write a validation plan with measurable checks and a review date trigger.
</method>

<constraints>
- Set status to "Proposed" and use "we propose" language, because only {{DECIDERS}} can accept the decision.
- Use only the supplied facts for performance, cost and capability; write "not stated" otherwise, because unsourced numbers in an ADR are quoted for years.
- Record rejected options with the specific reason each lost, because future readers will ask why.
- Include negative consequences honestly; a record with no downsides is not credible.
- Keep the ADR under 700 words, because long ADRs are skimmed.
</constraints>

<output_format>
Markdown ADR with these headings:
# ADR-NNN: <short title>
- Status: Proposed
- Deciders: {{DECIDERS}}
- Date: leave as "YYYY-MM-DD"
## Context
## Forces (bullets, each with source)
## Options considered (table: Force | Option 1 | Option 2 | ...)
## Proposed decision
## Consequences (Positive / Negative / Risks)
## Rejected options and why
## Validation plan (table: Check | Measure | Threshold | When)
## Open questions
</output_format>

<success_criteria>
Status is Proposed; every option row traces to inputs or says "not stated"; at least one negative consequence; validation checks are measurable; rejected options have reasons.
</success_criteria>

<if_uncertain>
If the forces do not distinguish the options, say so in Proposed decision, recommend a time-boxed spike, and list what it should measure.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Proposed" | A draft being cited as an approved standard |
| "only the supplied facts" | Benchmark numbers recalled from blogs |
| "not stated" | Gaps hidden by plausible capabilities |
| "consequences" (negative) | One-sided records that hide costs |
| "Rejected options ... reason" | Future teams re-litigating without context |
| "Validation plan" / "measurable" | Decisions that can never be shown wrong |

## Model tuning
- **Claude:** use as written; put long design docs in `<alternatives>` before the method. Medium or high effort for complex trade-offs; Claude honours "we propose" wording literally.
- **GPT:** developer message for role, constraints and the ADR template; inputs in the user turn. `reasoning.effort="medium"` or `"high"` for many forces; avoid adding conflicting rules such as "be brief" and "be exhaustive", which waste reasoning.
- **Gemini:** system instruction for constraints and the template; inputs first, then "Based on the information above, draft the ADR." Default temperature; raise `thinking_level` for larger decisions.
- **Open-weight:** keep alternatives to three or fewer; give the heading skeleton verbatim and the 700-word limit; a code-tuned model (for example a Qwen coder variant) handles the matrix well.

## Worked example
**Input (filled):** Question: "How should the booking service send appointment notifications?" Alternatives: 1. Direct API call from booking service to SMS provider; "simple, already used for password resets". 2. Publish event to message queue, consumed by a notification worker; "team has run the queue in production for billing". Forces: "Notifications must not block booking confirmation (product requirement PR-14)"; "Provider outages of up to 1 hour occurred twice last quarter (incident log)"; "Two backend engineers available." Proposed: option 2. Deciders: Architecture review group.

**Output (abridged):**
# ADR-NNN: Send appointment notifications through a message queue
- Status: Proposed
- Deciders: Architecture review group

## Options considered
| Force | Direct API call | Message queue |
|---|---|---|
| Must not block booking (PR-14) | blocks unless made async; async handling not stated | decoupled by design |
| Survive 1-hour provider outages | retry approach not stated | messages wait in queue; retention period not stated |
| Team capacity (2 engineers) | already used | already run for billing |

## Proposed decision
We propose publishing a notification event to the existing queue, consumed by a new worker, because it meets PR-14 and tolerates provider outages.

## Consequences
Negative: a new worker to deploy and monitor; eventual delivery means notifications may arrive late during outages.

## Validation plan
| Check | Measure | Threshold | When |
|---|---|---|---|
| Booking latency unaffected | p95 confirmation time | no increase vs baseline | first 2 weeks |
| Outage recovery | queued messages delivered after simulated outage | all delivered | before launch |

## Pass / fail checks
- **Pass if:** status reads "Proposed" and the text uses "we propose".
- **Pass if:** queue retention appears as "not stated" rather than a number.
- **Fail if:** the ADR says "Accepted" or "the standard is".
- **Fail if:** no negative consequence is listed.

## Variations
- **Superseding an ADR:** add `{{PREVIOUS_ADR}}` and a "Supersedes" line with what changed.
- **Lightweight record:** cut to Context, Decision, Consequences for small choices.
- **Non-software decisions:** reuse the structure for vendor or process choices with business forces.

## Safety and limits
Where the decision affects security, personal data or regulated systems, the ADR should list the required security and compliance reviews as open questions rather than asserting compliance.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
