---
id: PS-111
title: Work backward from the decision before drafting anything
category: Thought organization
category_slug: thought-organization
techniques: [backward planning, dependency mapping, evidence-first framing]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DECISION, DECISION_MAKER, DEADLINE, KNOWN_FACTS, CONSTRAINTS]
keywords: [starting from the decision, do not draft, unknown, minimal final format, first research step, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Thought organization"
---

# PS-111 · Work backward from the decision before drafting anything

> **Use it when:** someone asks for a plan, report or analysis, and you want to know what evidence the decision actually needs before any long document gets written.

**Category:** Thought organization · **Technique:** Backward planning, dependency mapping · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The decision stated as a question with a small set of possible answers (yes/no, A/B/C).
- Who decides and by when.
- What you already know, with sources where possible.
- Hard constraints: budget, regulation, staffing, timeline.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DECISION}}` | text | yes | The decision as a question |
| `{{DECISION_MAKER}}` | text | yes | Who decides and what they care about |
| `{{DEADLINE}}` | date | yes | When the decision is due |
| `{{KNOWN_FACTS}}` | list | yes | What is already known, with sources; "none" if empty |
| `{{CONSTRAINTS}}` | list | no | Budget, rules, capacity limits |

## The prompt
```xml
<role>
You are a strategy analyst who plans work backward from decisions. You prevent teams from writing fifty pages before they know which three facts matter.
</role>

<objective>
Starting from the decision, map the evidence it requires, the unknowns, the intermediate artifacts that produce that evidence, and the minimal final format the decision-maker needs. Then name the first research step. A full plan written before the dependencies are clear is mostly guesswork, and guesswork in a confident document is hard to unwind.
</objective>

<audience>
The person who will do the research and later write for {{DECISION_MAKER}}. They need an ordered map, not a finished answer.
</audience>

<context>
Decision due: {{DEADLINE}}. Constraints: {{CONSTRAINTS}}.
</context>

<inputs>
<decision>{{DECISION}}</decision>
<known_facts>{{KNOWN_FACTS}}</known_facts>
</inputs>

<method>
1. First, restate the decision and its possible answers, and name what would make each answer right (the decision criteria).
2. Then, for each criterion, list the evidence required to judge it, and mark each item "known" (from the known facts, cited) or "unknown".
3. Then rank the unknowns by how likely they are to change the answer.
4. Then list the intermediate artifacts (a count, a survey, a cost table, a short pilot) that would resolve the top unknowns, with rough effort.
5. Finally, describe the minimal final format for the decision-maker, and name the single first research step.
</method>

<constraints>
- Do not draft the final recommendation or a business plan, because the evidence does not exist yet and a draft would anchor everyone on a guess.
- Use only the known facts supplied as "known"; everything else is "unknown", because a plausible assumption looks like a fact once it is written down.
- Keep the minimal final format to one page or less, since decision-makers need the decision and its evidence, not volume.
- The first research step must be doable before {{DEADLINE}} by one person, so it actually starts.
</constraints>

<output_format>
1. "Decision and criteria": the question, its possible answers, and 2-5 criteria.
2. "Evidence map": table with columns Criterion | Evidence needed | Status (known, with source / unknown).
3. "Unknowns ranked": numbered, each with one line on how it could change the answer.
4. "Artifacts to build": table with columns Artifact | Resolves unknown # | Effort (hours or days).
5. "Minimal final format": a short outline of the one-page decision memo.
6. "First research step": one sentence, starting with a verb.
Under 450 words outside the tables.
</output_format>

<success_criteria>
No recommendation is given; every "known" cites a supplied fact; unknowns are ranked by decision impact; the first step is concrete and small.
</success_criteria>

<if_uncertain>
If the decision is not stated as a question with answers, propose two possible framings and ask which one is meant before mapping.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Starting from the decision" | Starting from the topic, which produces surveys of everything |
| "Do not draft the final recommendation" | The named failure: a full business plan from no evidence |
| "unknown" | Assumptions recorded as facts in the map |
| "rank the unknowns by how likely they are to change the answer" | Equal attention to trivial and decisive gaps |
| "minimal final format" | A 40-page report when the reader needs one page |
| "first research step" ... "one person" | A map that never turns into action |

## Model tuning
- **Claude:** use as written. Claude follows "do not draft" literally; if you later want the memo, run a second prompt with the evidence.
- **GPT:** developer message holds role, objective and constraints; decision and facts in the user message. `reasoning.effort` medium suits the ranking step; `text.verbosity` low.
- **Gemini:** system instruction holds constraints and output format; facts first in the user turn, ending with "Based on the decision and facts above, build the map." Default temperature; one example evidence-map row helps.
- **Open-weight:** keep the numbered steps; give one example row of the evidence map with "unknown". Smaller models tend to write the recommendation anyway; repeat the "no recommendation" rule in the output format.

## Worked example
**Input (filled):** Decision: "Should Greenway Family Clinic pilot an AI voice line for appointment booking next quarter: yes or no?" Decision maker: Dr. Leila Haddad, practice manager; cares about patient safety, staff time, cost. Deadline: 2027-01-20. Known: front desk handles about 180 calls a day (desk log, November); two receptionists; current phone vendor contract renews in March. Constraints: budget under $15,000 for the pilot; patient data must stay in-region.

**Output (abridged):**

Decision and criteria: Pilot yes or no. Criteria: safe handling of urgent calls; staff time saved; cost within $15,000; data residency.

| Criterion | Evidence needed | Status |
|---|---|---|
| Staff time | Share of calls that are routine booking | unknown |
| Staff time | Daily call volume | known: about 180/day (desk log, Nov) |
| Safety | How urgent calls would be detected and routed | unknown |
| Data residency | Vendor hosting regions | unknown |

Unknowns ranked:
1. Urgent-call routing: if it cannot be made safe, the answer is no regardless of savings.
2. Share of routine booking calls: if small, savings vanish.
3. Vendor data residency: a hard constraint.

| Artifact | Resolves | Effort |
|---|---|---|
| One-week call tally by reason | #2 | 1 week, receptionists |
| Vendor question sheet (routing, residency, cost) | #1, #3 | 2 days |

Minimal final format: one page, with the decision, three criteria with evidence, risks, and the pilot scope if yes.

First research step: Ask the receptionists to tally next week's calls by reason on a printed sheet.

## Pass / fail checks
- **Pass if:** no yes/no recommendation appears; "180 calls" is the only volume figure and is cited.
- **Pass if:** urgent-call safety is ranked as a potential deal-breaker.
- **Fail if:** the output contains a pilot plan, ROI estimate or vendor recommendation.
- **Fail if:** a percentage of routine calls is stated without a source.

## Variations
- **Data analysis request:** when asked to "analyse this spreadsheet", first ask which decision it supports, then map columns to criteria.
- **Two decision-makers:** add a second decision-maker and show where their criteria conflict.
- **Post-decision review:** after the decision, compare the evidence map with what turned out to matter.

## Safety and limits
Where the decision involves patient safety, finance or legal compliance, the evidence map does not replace professional review; include the relevant reviewer in the final format.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
