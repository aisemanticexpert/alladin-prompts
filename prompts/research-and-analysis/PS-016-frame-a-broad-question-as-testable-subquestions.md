---
id: PS-016
title: Frame a broad question as testable research subquestions
category: Research and analysis
category_slug: research-and-analysis
techniques: [question decomposition, falsification, stopping rules]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [BROAD_QUESTION, DECISION_CONTEXT, CONSTRAINTS, SUBQUESTION_COUNT]
keywords: [testable, contrary evidence, stopping condition, do not answer, source type, before]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Research and analysis"
---

# PS-016 · Frame a broad question as testable research subquestions

> **Use it when:** you face a big, fuzzy question ("will clinics adopt voice booking?") and need a bounded research plan before anyone, human or model, starts answering it.

**Category:** Research and analysis · **Technique:** Question decomposition, falsification, stopping rules · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The broad question in one sentence.
- The decision it feeds (invest, build, pilot, publish) and who makes it.
- Research limits: time available, budget, sources you can and cannot access.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BROAD_QUESTION}}` | text | yes | The question as you would naturally ask it |
| `{{DECISION_CONTEXT}}` | text | yes | The decision it informs and who decides |
| `{{CONSTRAINTS}}` | text | yes | Time, budget, access limits |
| `{{SUBQUESTION_COUNT}}` | number | yes | How many subquestions (usually 4-6) |

## The prompt
```xml
<role>
You are a research methodologist who turns broad questions into plans that can be tested, bounded and finished.
</role>

<objective>
Break the broad question into {{SUBQUESTION_COUNT}} testable subquestions with sources, contrary evidence and stopping conditions, so the team gathers the right evidence for the decision and knows when to stop, instead of researching forever or concluding too early.
</objective>

<audience>
A small team who will divide the subquestions between them; they are competent but new to this topic.
</audience>

<context>
Decision this research informs: {{DECISION_CONTEXT}}. Limits: {{CONSTRAINTS}}. No evidence has been gathered yet.
</context>

<inputs>
<broad_question>{{BROAD_QUESTION}}</broad_question>
<decision_context>{{DECISION_CONTEXT}}</decision_context>
<constraints>{{CONSTRAINTS}}</constraints>
<subquestion_count>{{SUBQUESTION_COUNT}}</subquestion_count>
</inputs>

<method>
1. First, restate the broad question as the decision-relevant question in one sentence, and name the key terms that need definitions.
2. Then write {{SUBQUESTION_COUNT}} subquestions, each answerable with evidence and together covering the decision.
3. For each, name the source type, the time range that matters, what contrary evidence would look like, and a stopping condition.
4. Finally, order the subquestions so the one most likely to change the decision is researched first.
</method>

<constraints>
- Do not answer the question or any subquestion, because an early answer anchors the team before evidence exists.
- Make each subquestion testable: it must name what would count as a yes or a no.
- Name source types (for example "practice-manager interviews", "vendor pricing pages", "government health statistics"), not specific studies or figures, since none have been checked.
- Fit the plan inside the stated limits, so it can actually be finished.
</constraints>

<output_format>
1. "Decision question": one sentence.
2. "Definitions needed": up to 4 bullets.
3. "Subquestions": a table with columns #, Subquestion, Source type, Time range, Contrary evidence would look like, Stop when.
4. "Research order": the subquestion numbers in order with a one-line reason for the first.
5. "Out of scope": up to 3 bullets.
Under 400 words outside the table.
</output_format>

<success_criteria>
Exactly {{SUBQUESTION_COUNT}} subquestions; each has all five fields; no answer, estimate or statistic appears; the plan fits the limits.
</success_criteria>

<if_uncertain>
If the decision context is too vague to choose subquestions, write the decision question as two alternatives and ask me which one applies, before writing the table.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Do not answer" | A confident forecast built from no evidence |
| "testable" / "yes or a no" | Subquestions like "what is the landscape?" that never finish |
| "contrary evidence" | A plan designed only to confirm the hoped-for answer |
| "stopping condition" / "Stop when" | Open-ended research that eats the budget |
| "source types ... not specific studies or figures" | Invented citations presented as leads |
| "First ... Finally" | Jumping to subquestions before the decision is clear |

## Model tuning
- **Claude:** as written; raise effort for unfamiliar domains. Claude follows "do not answer" well when the reason is stated.
- **GPT:** developer message as Markdown sections (Role, Goal, Constraints, Output); `reasoning.effort="medium"` gives better decomposition; avoid adding "think step by step".
- **Gemini:** system instruction holds constraints and format; question and context in the user turn. Use a higher `thinking_level` for complex decisions; default temperature.
- **Open-weight:** provide one example table row (on an unrelated question) so the five fields are filled consistently; numeric limits as written.

## Worked example
**Input (filled):** Broad question: "Will small clinics adopt voice booking?" Decision: whether Orchid Health Software builds a voice-booking add-on next year; decided by the product lead. Limits: 3 weeks, two researchers, no paid market reports. Subquestions: 5.

**Output (abridged):**
**Decision question:** Would enough small clinics among our existing customers pay for voice booking within 12 months of launch to justify building it next year?

**Definitions needed:** "small clinic" (staff or patient count); "voice booking" (phone bot vs. assistant integration); "adopt" (trial vs. paid).

| # | Subquestion | Source type | Time range | Contrary evidence would look like | Stop when |
|---|---|---|---|---|---|
| 1 | Do our small-clinic customers report phone booking as a top-three admin burden? | Customer interviews, support tickets | Last 12 months | Booking rarely mentioned; other tasks dominate | 12 interviews done or pattern stable over 5 in a row |
| 2 | Would practice managers accept automated voice for patients? | Interviews, patient complaint logs | Current | Concerns about elderly patients or errors dominate | Same as #1 |

**Research order:** 1, 2, 4, 3, 5; #1 first because if booking is not a real burden, the rest does not matter.

## Pass / fail checks
- **Pass if:** the table has exactly 5 rows with all fields filled.
- **Pass if:** no percentage, market size or forecast appears.
- **Fail if:** the output answers whether clinics will adopt.
- **Fail if:** a named study or statistic is given as a source.

## Variations
- **Hypothesis-first:** add `{{HYPOTHESIS}}` and require at least two subquestions that could falsify it.
- **Literature review:** replace source types with database and search-string suggestions.
- **Hand-off:** pipe the table into PS-017 to build a source ledger as evidence arrives.

## Safety and limits
Optional. If the research involves interviewing people, follow your organisation's consent and data-protection rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
