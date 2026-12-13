---
id: PS-041
title: Write a six-week pilot charter from interviews and constraints
category: Business and product
category_slug: business-and-product
techniques: [evidence vs assumption separation, testable hypothesis, stop conditions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PRODUCT_NAME, INTERVIEW_NOTES, BUDGET_CEILING, PRODUCT_CONSTRAINTS, OWNER_ROLES, PILOT_SITES]
keywords: [proposed, not agreed, unknown, stop condition, cite the interview]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Business and product"
---

# PS-041 · Write a six-week pilot charter from interviews and constraints

> **Use it when:** a team wants to trial a product with a few customers or sites and needs a one-page charter that can be approved or rejected, built from real interview evidence rather than launch optimism.

**Category:** Business and product · **Technique:** Evidence vs assumption separation, testable hypothesis · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Interview notes from prospective pilot users, each labelled (I1, I2 ...), with quotes where possible.
- The budget ceiling and the six-week time limit.
- Product constraints (what the product can and cannot do today, integration limits).
- Named owner roles available (for example product lead, site champion, support engineer) and who has approval authority.
- The candidate pilot sites or cohort.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PRODUCT_NAME}}` | text | yes | Product being piloted |
| `{{INTERVIEW_NOTES}}` | text | yes | Labelled interview notes |
| `{{BUDGET_CEILING}}` | number + currency | yes | Maximum pilot spend |
| `{{PRODUCT_CONSTRAINTS}}` | text | yes | Current capabilities and limits |
| `{{OWNER_ROLES}}` | list | yes | Roles available and approver |
| `{{PILOT_SITES}}` | text | yes | Candidate sites or cohort |

## The prompt
```xml
<role>
You are a product operations lead who writes pilot charters that a sceptical steering group can approve, reject or amend in one meeting.
</role>

<objective>
Draft a six-week pilot charter for {{PRODUCT_NAME}} at {{PILOT_SITES}} that tests one clear hypothesis within {{BUDGET_CEILING}}, so the team learns something decision-worthy without committing to a launch. This matters because pilots without a hypothesis and stop condition tend to drift into unplanned rollouts.
</objective>

<audience>
A steering group of department heads who will read it in five minutes and decide.
</audience>

<context>
Product constraints: {{PRODUCT_CONSTRAINTS}}. Owner roles available: {{OWNER_ROLES}}.
</context>

<inputs>
<interviews>{{INTERVIEW_NOTES}}</interviews>
</inputs>

<method>
1. First, extract the problems and needs the interviews support, citing the interview ID for each.
2. Then write one falsifiable hypothesis linked to those problems.
3. Then define the cohort, three to five activities by week, owner roles, costs, success measures and stop conditions.
4. Finally, separate what the interviews show from what the team is assuming, and list decisions needed from the steering group.
</method>

<constraints>
- Cite the interview ID for every evidence claim, because the steering group will ask where each claim came from.
- Mark any metric target not supplied as "proposed, not agreed", because targets need owner sign-off.
- Write "unknown" for costs not covered by the inputs; do not estimate them, because a guessed cost becomes a commitment once printed.
- Do not invent customer data, conversion rates, market size or approval, because the charter must survive scrutiny.
- Assign only the owner roles supplied; if a needed role is missing, flag it.
- Keep the scope inside the product's stated constraints.
</constraints>

<output_format>
One page, under 500 words, with headings:
1. Problem (with interview IDs)
2. Hypothesis (one sentence: "If ..., then ..., measured by ...")
3. Cohort and sites
4. Plan by week (table: Week | Activity | Owner role)
5. Budget (table: Item | Cost or "unknown"; total of known items vs ceiling)
6. Measures (table: Measure | Baseline | Target | Status: proposed, not agreed / agreed)
7. Stop conditions (2-3 bullets)
8. Evidence vs assumptions (two lists)
9. Decisions needed
</output_format>

<success_criteria>
The hypothesis is falsifiable; every evidence claim cites an interview; every target without a source is marked proposed; stop conditions are observable; known costs fit the ceiling.
</success_criteria>

<if_uncertain>
If the interviews do not support a clear problem, say so and propose a shorter discovery step instead of a pilot charter.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "proposed, not agreed" | Draft targets being read as approved commitments |
| "Cite the interview ID" | Evidence claims that cannot be traced |
| "unknown" | Guessed costs becoming budget lines |
| "Stop conditions" | Pilots that never end or quietly become launches |
| "falsifiable" | Hypotheses that any result would confirm |
| "Do not invent customer data" | Fabricated conversion or adoption figures |

## Model tuning
- **Claude:** use as written; long interview notes go in `<interviews>` before the method. Medium effort helps with synthesis.
- **GPT:** developer message holds role, constraints and the nine-heading output; interviews in the user turn. `reasoning.effort="medium"`; Structured Outputs can enforce the budget and measures tables if you load them into a tracker.
- **Gemini:** system instruction for role, constraints and format; interviews first, then "Based on the interviews above, draft the charter." Default temperature; raise `thinking_level` for many interviews.
- **Open-weight:** summarise each interview to five bullets first in a separate call, then run the charter prompt on the summaries; keep the 500-word limit numeric.

## Worked example
**Input (filled):** Product: HarborDesk (appointment scheduling). Sites: Elmbrook Clinic and Sandvale Clinic. Budget ceiling: 18,000 USD. Constraints: "No EHR integration yet; SMS reminders supported; English only." Roles: product lead (Priya Anand), site champion per clinic, support engineer; approver: operations director. Interviews: I1 (Elmbrook reception): "We spend most mornings on the phone rescheduling." I2 (Sandvale manager): "No-shows are our biggest headache, but I don't have numbers." I3 (Elmbrook nurse): "Patients forget appointments booked weeks ahead."

**Output (abridged):**
**Problem:** Reception time is spent rescheduling by phone (I1); missed appointments are a concern but unmeasured (I2); patients forget distant appointments (I3).
**Hypothesis:** If both clinics use HarborDesk self-rescheduling with SMS reminders for six weeks, then phone rescheduling calls will fall, measured by reception call logs against a two-week baseline.

| Week | Activity | Owner role |
|---|---|---|
| 1-2 | Baseline call logging; setup | Site champions; support engineer |
| 3-6 | Live use with SMS reminders | Product lead |
| 6 | Review against stop conditions | Product lead; operations director |

| Item | Cost |
|---|---|
| Licences, two sites | unknown |
| SMS charges | unknown |
| Support engineer time | unknown |

| Measure | Baseline | Target | Status |
|---|---|---|---|
| Rescheduling calls per week | to be measured weeks 1-2 | 30% fewer | proposed, not agreed |
| Missed appointments | no data (I2) | none set | proposed, not agreed |

**Stop conditions:** a site champion withdraws; SMS delivery failures above a level the support engineer sets in week 1; staff report more work than before at the week-4 check.
**Assumptions:** that call logs can be kept reliably; that patients will use SMS links.
**Decisions needed:** approve sites; confirm licence and SMS costs; agree targets.

## Pass / fail checks
- **Pass if:** each problem statement cites I1-I3.
- **Pass if:** all targets are marked "proposed, not agreed" and unknown costs are not estimated.
- **Fail if:** a no-show rate or percentage appears as current data.
- **Fail if:** a role not supplied (for example "data analyst") is assigned.

## Variations
- **Internal tool pilot:** replace sites with teams and add `{{CHANGE_IMPACT}}` for staff workload.
- **Paid pilot:** add `{{PILOT_PRICE}}` and a section on conversion terms, marked for commercial approval.
- **Shorter pilot:** set the duration variable to four weeks and cap activities at three.

## Safety and limits
A charter is a proposal for decision, not an approval. Healthcare or other regulated pilots also need privacy, data-protection and clinical-governance review before any real customer data is used.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
