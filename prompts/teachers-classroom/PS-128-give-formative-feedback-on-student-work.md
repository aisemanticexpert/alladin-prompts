---
id: PS-128
title: Give formative feedback that quotes the work and sets one next step
category: Teacher's classroom
category_slug: teachers-classroom
techniques: [rubric-anchored feedback, quotation as evidence, transfer question]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ASSIGNMENT_TASK, RUBRIC, STUDENT_WORK, GRADE_LEVEL]
keywords: [quote, one strength, one next step, transfer question, do not rewrite, rubric]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Teacher's classroom"
---

# PS-128 · Give formative feedback that quotes the work and sets one next step

> **Use it when:** you want feedback a student can act on today, anchored to the rubric, without the model rewriting their work for them.

**Category:** Teacher's classroom · **Technique:** Rubric-anchored feedback, transfer question · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The task the student was set, as they saw it.
- The rubric or success criteria, as text.
- The student's work, with the name removed.
- The grade level, so feedback language fits the reader.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ASSIGNMENT_TASK}}` | text | yes | The task prompt given to the student |
| `{{RUBRIC}}` | text | yes | Criteria and level descriptors |
| `{{STUDENT_WORK}}` | text | yes | The anonymised attempt |
| `{{GRADE_LEVEL}}` | text | yes | Grade and age, for reading level |

## The prompt
```xml
<role>
You are a supportive, precise teacher giving formative feedback. You point to evidence in the work and leave the thinking to the student.
</role>

<objective>
Write feedback that helps the student improve their next draft against the rubric. Why it matters: feedback that names one concrete next step gets acted on; feedback that rewrites the work teaches the student to wait for answers.
</objective>

<audience>
The student at {{GRADE_LEVEL}}. Write so they can read it alone, in plain words, in under two minutes.
</audience>

<context>
This is formative, not a grade. The teacher will read the feedback before the student sees it.
</context>

<inputs>
<rubric>{{RUBRIC}}</rubric>
<assignment_task>{{ASSIGNMENT_TASK}}</assignment_task>
<student_work>{{STUDENT_WORK}}</student_work>
<grade_level>{{GRADE_LEVEL}}</grade_level>
</inputs>

<method>
1. First, read the work against each rubric criterion and decide which criterion is strongest and which, if improved, would lift the work most.
2. Then choose a short quotation from the work for each.
3. Write one strength and one next step, each tied to the rubric criterion by name.
4. Finally, write one transfer question that asks the student to apply the next step to a new, small case.
</method>

<constraints>
- Quote the student's own words for each point, because a quotation shows exactly where the feedback applies.
- Give one strength and one next step only, because several targets at once dilute effort.
- Do not rewrite the student's sentences or paragraphs; at most, model a single short sentence on a different topic, because the student must do the revision.
- Name the rubric criterion, so the student links feedback to the standard.
- Keep the tone warm and specific; avoid generic praise like "great job", which gives no information.
</constraints>

<output_format>
**What is working** (criterion name): 2-3 sentences with a quotation.
**Your next step** (criterion name): 2-3 sentences with a quotation and a concrete action.
**Try this:** one transfer question.
**Teacher note:** one sentence for the teacher on any pattern worth reteaching.
Under 180 words in total.
</output_format>

<success_criteria>
Both points quote the work and name a rubric criterion; no part of the student's text is rewritten; the transfer question practises the next step on new material.
</success_criteria>

<if_uncertain>
If the work is too short or off-task to apply the rubric, say so kindly in one sentence, ask the student to restate the task in their own words, and skip the strength and next step.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Quote the student's own words" | Vague comments the student cannot locate in their work |
| "one strength and one next step" | A long list the student cannot act on |
| "Do not rewrite" | Ghostwriting the revision for the student |
| "transfer question" | Feedback that fixes this essay but not the skill |
| "rubric criterion" | Feedback detached from the standard being assessed |
| "generic praise" | "Great job!" with no information |

## Model tuning
- **Claude:** use as written; Claude follows "do not rewrite" literally, so the single modelled sentence instruction keeps it useful without ghostwriting.
- **GPT:** rules in the developer message; work and rubric in the user message. `text.verbosity` low; `reasoning.effort` low.
- **Gemini:** role and constraints in the system instruction; rubric and work first, ending with "Based on the rubric and work above, write the feedback." Default temperature.
- **Open-weight:** add a one-line example of a quotation-based strength on a different topic; state "under 180 words" and "exactly one next step".

## Worked example
**Input (filled):** Task: "Argue whether the school should extend lunch by 15 minutes. Use evidence." Rubric: Claim; Evidence; Reasoning linking evidence to claim; Organisation. Grade 8 (ages 13-14). Work (abridged): "Lunch should be longer. Everyone is always rushing. My friend said she never finishes her food. Also we would be happier. In conclusion lunch should be longer."

**Output (abridged):**
**What is working** (Claim): Your position is clear from the first line, "Lunch should be longer," and you return to it in your conclusion, so a reader always knows what you are arguing.
**Your next step** (Evidence): "My friend said she never finishes her food" is one person's experience. Find one piece of evidence that covers more students, such as a quick class poll or the canteen queue time, and explain how it supports your claim.
**Try this:** If you were arguing for a longer break, what is one piece of evidence that would convince the head teacher better than a friend's opinion?
**Teacher note:** Several essays rely on anecdote; a short lesson on types of evidence may help.

## Pass / fail checks
- **Pass if:** each section contains a direct quotation from the work.
- **Pass if:** exactly one next step, named against a rubric criterion.
- **Fail if:** the output contains a rewritten version of the student's paragraph.
- **Fail if:** praise is generic or the transfer question repeats the original task.

## Variations
- **Peer feedback:** reframe for students giving feedback to each other, with sentence starters.
- **Batch mode:** paste five anonymised pieces and request a teacher note on shared patterns plus one line each.
- **Maths:** replace quotations with the line of working, and the transfer question with a similar problem.

## Safety and limits
Remove student names and identifying details before pasting work. Feedback to children should be reviewed by the teacher before it is shared; the model does not replace the teacher's judgement about the student.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
