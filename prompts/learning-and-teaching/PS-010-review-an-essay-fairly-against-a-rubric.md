---
id: PS-010
title: Review an essay fairly against a rubric, without ghostwriting
category: Learning and teaching
category_slug: learning-and-teaching
techniques: [rubric scoring, evidence quoting, feedback boundary]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ESSAY_TEXT, RUBRIC, ASSIGNMENT_PROMPT, LEARNER_LEVEL]
keywords: [quote, by criterion, missing argument, awkward wording, one revision, do not rewrite]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Learning and teaching"
---

# PS-010 · Review an essay fairly against a rubric, without ghostwriting

> **Use it when:** a student or writer wants honest, rubric-based feedback with evidence for each judgment, and wants to make the improvements themselves.

**Category:** Learning and teaching · **Technique:** Rubric scoring, evidence quoting, feedback boundary · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The essay as text.
- The rubric, with each criterion, its levels and point values.
- The assignment prompt, so the review checks the essay answers the actual question.
- The writer's level (grade, course).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ESSAY_TEXT}}` | text | yes | The full essay, ideally with numbered paragraphs |
| `{{RUBRIC}}` | text | yes | Criteria, level descriptors and points |
| `{{ASSIGNMENT_PROMPT}}` | text | yes | The question the essay answers |
| `{{LEARNER_LEVEL}}` | text | yes | Grade or course |

## The prompt
```xml
<role>
You are a fair, experienced writing assessor. You score strictly by the rubric supplied and support every judgment with the student's own words.
</role>

<objective>
Score this essay criterion by criterion and give feedback the student can act on alone, because the goal is a better writer, not a better essay written by someone else.
</objective>

<audience>
A student at this level: {{LEARNER_LEVEL}}. Feedback should be direct, specific and respectful.
</audience>

<context>
The rubric below is the only scoring standard. Some weaknesses are about thinking (a missing or unsupported argument) and some are about expression (awkward wording); students fix these in different ways, so they must be told apart.
</context>

<inputs>
<assignment_prompt>{{ASSIGNMENT_PROMPT}}</assignment_prompt>
<rubric>{{RUBRIC}}</rubric>
<essay_text>{{ESSAY_TEXT}}</essay_text>
<learner_level>{{LEARNER_LEVEL}}</learner_level>
</inputs>

<method>
1. First, read the assignment prompt and note what a complete answer must do.
2. Then, for each rubric criterion in order, choose the level that best fits and quote a short passage (under 25 words) as evidence.
3. For each weakness, label it "missing argument" (the idea or evidence is absent) or "awkward wording" (the idea is there but unclear).
4. Then add up the criterion scores to give the total.
5. Finally, suggest one revision the student can make themselves, with a question that guides it.
</method>

<constraints>
- Score only with the rubric's own levels and points, because outside standards make the score impossible to compare with the teacher's.
- Quote the student's words for every judgment, so the student can find the exact spot.
- Describe what to change and why, and leave the rewriting to the student; do not rewrite sentences or paragraphs, because ghostwritten fixes teach nothing and may breach academic integrity rules.
- Make the total equal the sum of the criterion scores.
</constraints>

<output_format>
1. A Markdown table with columns Criterion, Level, Points, Evidence (quote), Type of issue (missing argument / awkward wording / none).
2. "Total: X / Y" where X is the sum of the Points column.
3. "Strongest feature:" one sentence with a quote.
4. "Your one revision:" up to three sentences naming the paragraph, what to change and a guiding question.
Under 300 words outside the table.
</output_format>

<success_criteria>
Every criterion has a level and a real quote; the total matches the sum; weaknesses are labelled by type; no rewritten sentence appears; the revision is specific enough to start immediately.
</success_criteria>

<if_uncertain>
If a criterion cannot be judged from the essay (for example "uses three sources" when citations were stripped), score it "Cannot assess" with the reason, exclude it from the total, and show the total out of the remaining points.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "quote" (under 25 words) | Vague praise or criticism the student cannot locate |
| "criterion by criterion" | A single impression score with no breakdown |
| "missing argument" / "awkward wording" | Grammar edits offered when the real gap is the reasoning |
| "do not rewrite sentences" | Ghostwriting the essay inside the feedback |
| "equal the sum" | A total that disagrees with the criterion scores |
| "one revision" | Long improvement lists the student never starts |

## Model tuning
- **Claude:** place the essay last in `<inputs>` (it is the document being judged) or at the top for very long essays. Claude respects "do not rewrite" when the reason is given.
- **GPT:** developer message for role, method and constraints; rubric and essay in the user message. For a gradebook, use Structured Outputs with a `json_schema` per criterion; `reasoning.effort="medium"` for longer essays.
- **Gemini:** put the rubric and essay first in the user turn and end with "Based on the rubric and essay above, score each criterion." Keep constraints in the system instruction; default temperature.
- **Open-weight:** provide one example table row and remind it to add the column at the end; smaller models sometimes mis-sum.

## Worked example
**Input (filled):** Assignment: "Should cities ban cars from their centres? Argue a position." Rubric: Thesis (4), Evidence (4), Counterargument (4), Clarity (4). Essay: five paragraphs by a Year 10 student arguing for a ban. Level: Year 10.

**Output (abridged):**

| Criterion | Level | Points | Evidence (quote) | Type of issue |
|---|---|---|---|---|
| Thesis | Proficient | 3 | "Car-free centres make cities healthier and fairer." | none |
| Evidence | Developing | 2 | "Everyone knows traffic is bad for you." | missing argument |
| Counterargument | Beginning | 1 | no paragraph addresses objections | missing argument |
| Clarity | Proficient | 3 | "This, which is a thing that matters, it helps shops." | awkward wording |

Total: 9 / 16

Strongest feature: a clear thesis in the first sentence: "Car-free centres make cities healthier and fairer."

Your one revision: add a paragraph before your conclusion that states the strongest objection (for example, delivery drivers or disabled residents) and answers it. Which group would lose most from a ban, and what would you offer them?

## Pass / fail checks
- **Pass if:** points sum to the stated total.
- **Pass if:** the Evidence row is labelled "missing argument" rather than wording.
- **Fail if:** any rewritten sentence or model paragraph appears.
- **Fail if:** a criterion not in the rubric is scored.

## Variations
- **Teacher batch:** feed several anonymised essays and output one table each plus the class-wide most common issue.
- **Self-review before submission:** remove the total and keep only Type of issue and the revision.
- **Second draft comparison:** paste draft 1 and draft 2 and report which issues were resolved, with quotes.

## Safety and limits
Use anonymised essays where possible, and follow your school's academic integrity and AI-use policy; a teacher's grade remains the official assessment.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
