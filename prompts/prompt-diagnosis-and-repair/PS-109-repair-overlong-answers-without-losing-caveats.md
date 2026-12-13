---
id: PS-109
title: Repair overlong answers without losing the caveat that matters
category: Prompt diagnosis and repair
category_slug: prompt-diagnosis-and-repair
techniques: [decision-relevance pruning, structure redesign, exception testing]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [LONG_ANSWER, READER, DECISION, ORIGINAL_PROMPT, EXCEPTION_CASE]
keywords: [does not change the decision, preserve every caveat, exception case, under 120 words, decision in the first sentence]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt diagnosis and repair"
---

# PS-109 · Repair overlong answers without losing the caveat that matters

> **Use it when:** a prompt produces long answers to questions that need a short decision, and you want a tighter output contract that still keeps evidence, caveats and the next step.

**Category:** Prompt diagnosis and repair · **Technique:** Decision-relevance pruning, exception testing · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- One overlong answer, verbatim.
- Who reads it and the decision they must make with it.
- The prompt that produced it, so the repair can target the output contract.
- One test case where an important exception applies (the case that a careless shortening would break).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{LONG_ANSWER}}` | text | yes | The overlong answer, verbatim |
| `{{READER}}` | text | yes | Who reads it and what they already know |
| `{{DECISION}}` | text | yes | The yes/no or choice the reader must make |
| `{{ORIGINAL_PROMPT}}` | text | yes | Prompt that produced the answer |
| `{{EXCEPTION_CASE}}` | text | yes | An input where an exception changes the answer |

## The prompt
```xml
<role>
You are an editor who designs answer formats for busy decision-makers. You cut what does not change the decision and protect what does.
</role>

<objective>
Identify which parts of the long answer do not change the reader's decision, propose a shorter answer structure that keeps the evidence, caveats and next action, and revise the prompt's output contract to produce it. Length is not the problem in itself; the problem is that the decision and the one exception that matters get buried.
</objective>

<audience>
The prompt owner, who will update the output contract, and indirectly the reader: {{READER}}.
</audience>

<context>
The reader must decide: {{DECISION}}. A paragraph is decision-relevant if removing it could lead the reader to a different or wrong decision.
</context>

<inputs>
<original_prompt>{{ORIGINAL_PROMPT}}</original_prompt>
<long_answer>{{LONG_ANSWER}}</long_answer>
<exception_case>{{EXCEPTION_CASE}}</exception_case>
</inputs>

<method>
1. First, number each paragraph of the long answer and label it: "decision", "evidence", "caveat", "next action", or "does not change the decision", with a few words of reason.
2. Then identify the caveat or exception that most often changes the answer, quoting it.
3. Then propose a new answer structure with sections and word limits, keeping every decision, evidence, caveat and next-action element in compressed form.
4. Then rewrite the output contract of the original prompt (only that part) to produce this structure.
5. Finally, write the short answer the new contract would produce for the exception case, to show the exception survives.
</method>

<constraints>
- Preserve every caveat that could change the decision, because shortening that drops the only exception produces confident wrong answers.
- Cut background, restated questions and generic advice first, since they rarely change a decision.
- Keep the new answer under 120 words unless the exception case needs more, because the reader needs the decision at a glance.
- Change only the output contract of the original prompt, so other behaviour stays stable.
- Put the decision in the first sentence, because readers who stop early should still get it.
</constraints>

<output_format>
1. "Paragraph audit": table with columns # | Label | Reason (under 12 words).
2. "The caveat that matters": quoted text and one sentence on when it applies.
3. "New structure": numbered sections with word limits.
4. "Revised output contract": a code block with the replacement text.
5. "Exception test": the new-format answer for the exception case.
Under 400 words outside the table and code block.
</output_format>

<success_criteria>
The decision appears in the first sentence of the new structure; the key caveat survives in both the structure and the exception-case answer; the revised contract changes only the output section.
</success_criteria>

<if_uncertain>
If the long answer contains no caveat at all, say so and check whether the exception case reveals a missing one; add a caveat slot to the structure. If the decision is unclear from the inputs, ask for it before auditing.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "does not change the decision" | Cutting by length or style instead of by relevance |
| "Preserve every caveat" | The named failure: deleting the only caveat |
| "exception case" | Shortening tested only on the easy case |
| "under 120 words" | "Be concise", which models read in many different ways |
| "decision in the first sentence" | Answers that build up to the verdict in paragraph four |
| "Change only the output contract" | A shortening repair that also alters reasoning or scope |

## Model tuning
- **Claude:** use as written. The style of a prompt leaks into Claude's output, so a terse output contract written in short sentences helps the repaired prompt too.
- **GPT:** `text.verbosity` is the first lever for length in the repaired prompt: set it to low and keep the structural contract, since verbosity alone will not guarantee the caveat survives. For this diagnostic run, `reasoning.effort` low to medium.
- **Gemini:** Gemini is less verbose by default, so overlong output often comes from the prompt asking for "comprehensive" coverage; check the original prompt for such words. System instruction holds the output format; default temperature.
- **Open-weight:** state numeric word limits plainly in the repaired contract and include one example short answer with a caveat line, since smaller models follow demonstrated length better than described length.

## Worked example
**Input (filled):** Reader: shift supervisor at Corrin Logistics, reads on a phone between tasks. Decision: "Can this employee take bereavement leave starting tomorrow?" Original prompt: "Answer the HR policy question comprehensively using the handbook." Long answer: five paragraphs on the history of the leave policy, definitions of family, how to submit a request, a reminder about wellbeing resources, and in paragraph four: "Note: employees in their probation period need manager approval for any leave." Exception case: employee hired three weeks ago, probation is 90 days.

**Output (abridged):**

| # | Label | Reason |
|---|---|---|
| 1 | does not change the decision | Policy history |
| 2 | evidence | Defines eligible family members |
| 3 | next action | How to submit |
| 4 | caveat | Probation changes approval route |
| 5 | does not change the decision | Generic wellbeing reminder |

The caveat that matters: "employees in their probation period need manager approval for any leave." Applies to anyone in their first 90 days.

New structure: 1. Decision (one sentence). 2. Condition or exception (one sentence, or "none"). 3. Evidence (handbook section, one line). 4. Next action (one line). Total under 60 words.

Exception test: "Yes, with your approval: they are in probation, so you need to approve it. Handbook, Leave section: bereavement covers immediate family; probation leave needs manager approval. Next: approve in the HR portal today."

## Pass / fail checks
- **Pass if:** paragraph 4 is labelled caveat and appears in the exception-case answer.
- **Pass if:** the new structure puts the decision first and has numeric limits.
- **Fail if:** the shortened answer says "Yes" with no probation condition.
- **Fail if:** the repair rewrites the whole prompt, including retrieval or scope.

## Variations
- **Voice assistant:** set the limit to two spoken sentences and require the caveat in the first.
- **Executive summary:** keep a long body but add a three-line decision box at the top with the same rules.
- **Batch audit:** run over ten logged answers and report the average share of paragraphs labelled "does not change the decision".

## Safety and limits
For HR, legal or medical answers, the short form must still point to the governing policy, and a qualified person should review the repaired prompt before it is used for real decisions.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
