---
id: PS-126
title: Design a diagnostic question that exposes one misconception
category: Teacher's classroom
category_slug: teachers-classroom
techniques: [misconception targeting, distractor design, answer-withholding]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SYLLABUS_OBJECTIVE, GRADE_LEVEL, TARGET_MISCONCEPTION, PRIOR_KNOWLEDGE, ITEM_FORMAT]
keywords: [one question, reveals, plausible, student-facing, do not reveal, expected answer features]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Teacher's classroom"
---

# PS-126 · Design a diagnostic question that exposes one misconception

> **Use it when:** you want one question whose wrong answers tell you exactly which misunderstanding a student holds, not just whether they memorised a fact.

**Category:** Teacher's classroom · **Technique:** Misconception targeting, distractor design · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The exact syllabus or curriculum objective, copied from your scheme of work.
- The grade level and what students have already been taught on this topic.
- One misconception you have actually seen in student work (a quoted wrong answer is ideal).
- The format you can use in class: multiple choice, short answer, or a mini whiteboard prompt.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SYLLABUS_OBJECTIVE}}` | text | yes | The objective, verbatim from the curriculum |
| `{{GRADE_LEVEL}}` | text | yes | Year or grade and age range |
| `{{TARGET_MISCONCEPTION}}` | text | yes | The specific wrong idea to surface, ideally with a student quote |
| `{{PRIOR_KNOWLEDGE}}` | text | yes | What has been taught already |
| `{{ITEM_FORMAT}}` | enum: multiple choice, short answer, whiteboard | yes | How students will respond |

## The prompt
```xml
<role>
You are an experienced assessment designer who writes diagnostic items for classroom teachers. You design questions so that each wrong answer points to a specific reasoning error.
</role>

<objective>
Write one question that reveals whether a student holds the target misconception about the syllabus objective. Why it matters: a recall question tells the teacher who remembered; a diagnostic question tells the teacher what to reteach and to whom, in the next lesson.
</objective>

<audience>
Two readers: the students at {{GRADE_LEVEL}}, who see only the student-facing question, and the teacher, who sees the full rubric.
</audience>

<context>
The teacher will use this as a hinge question during a lesson and decide in under two minutes whether to move on or reteach.
</context>

<inputs>
<syllabus_objective>{{SYLLABUS_OBJECTIVE}}</syllabus_objective>
<grade_level>{{GRADE_LEVEL}}</grade_level>
<target_misconception>{{TARGET_MISCONCEPTION}}</target_misconception>
<prior_knowledge>{{PRIOR_KNOWLEDGE}}</prior_knowledge>
<item_format>{{ITEM_FORMAT}}</item_format>
</inputs>

<method>
1. First, restate the misconception as a rule the student is following ("the student believes ...").
2. Then design a situation where that rule gives a different answer from correct reasoning, using only ideas listed in prior knowledge.
3. Write the student-facing question in the requested format.
4. Write two plausible wrong answers: one produced by the target misconception and one by a second common error you name.
5. Finally, write the expected answer features and what each response tells the teacher to do next.
</method>

<constraints>
- Write exactly one question, because a hinge question must be answerable and readable in under a minute.
- The student-facing section must not reveal or hint at the correct answer, because students will see it projected.
- Keep numbers small and vocabulary at the grade level, so that arithmetic or reading load does not mask the concept.
- Use only content in the objective and prior knowledge, because untaught content turns diagnosis into a test of exposure.
- Avoid a recall-only item; the question must require applying the idea.
</constraints>

<output_format>
## Student-facing question
(The question only; options labelled A-D if multiple choice.)

## Teacher rubric
- Correct answer and the reasoning that produces it (2-3 sentences)
- Expected answer features: 2-4 bullets
- Wrong answer 1: the answer, the misconception that produces it, next teaching move
- Wrong answer 2: the answer, the error that produces it, next teaching move
- Decision rule: one sentence on when to move on versus reteach

Total under 300 words.
</output_format>

<success_criteria>
A student holding the misconception would reliably pick wrong answer 1; a student with correct reasoning would not; the student-facing text contains no hint of the answer.
</success_criteria>

<if_uncertain>
If the misconception is too vague to design against (for example "struggles with fractions"), ask one clarifying question about what students actually wrote, and stop until the teacher replies.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly one question" | A worksheet of ten loosely related items |
| "reveals" | A recall question that only checks memory |
| "plausible wrong answers" | Silly distractors no real student would choose |
| "student-facing" | Teacher notes leaking into the projected question |
| "must not reveal or hint" | Answer cues in wording or option order |
| "Expected answer features" | A rubric that only says "correct" with no evidence to look for |

## Model tuning
- **Claude:** use as written; ask for the rule restatement first, which Claude follows literally and which sharpens the distractors.
- **GPT:** put role, constraints and output format in the developer message as Markdown headers; inputs in the user message. `reasoning.effort` medium; `text.verbosity` low.
- **Gemini:** place role, constraints and output format in the system instruction; inputs first in the user turn, ending with "Based on the inputs above, write the diagnostic item." Keep temperature at default 1.0.
- **Open-weight:** keep the numbered method and add one short sample rubric line for a different topic, so the model copies the structure; state "under 300 words" plainly.

## Worked example
**Input (filled):** Objective: "Compare the mean and median of a data set and explain the effect of an outlier." Grade: Year 7 (ages 11-12). Misconception: Student wrote "the outlier pulls both the mean and the median the same amount." Prior knowledge: calculating mean and median of up to seven whole numbers. Format: multiple choice.

**Output (abridged):**

## Student-facing question
Priya's quiz scores are 6, 7, 7, 8, 9. Her next score is 30. Which statement is true about the six scores compared with the first five?
A. The mean and median both rise by the same amount.
B. The mean rises a lot; the median rises a little.
C. The median rises a lot; the mean stays the same.
D. Neither changes, because 30 is an outlier.

## Teacher rubric
- Correct: B. Mean goes from 7.4 to 11.17; median goes from 7 to 7.5.
- Expected features: computes or reasons about both measures; notes median depends on position, not size.
- Wrong answer 1 (A): target misconception, treats both measures as sums. Reteach median as "middle position" with a number line.
- Wrong answer 2 (D): believes outliers are ignored automatically. Clarify that outliers are included unless removed on purpose.
- Decision rule: if more than a handful choose A or D, reteach before moving to range.

## Pass / fail checks
- **Pass if:** one question; option A maps to the stated misconception; arithmetic in the rubric is correct.
- **Pass if:** the student-facing section contains no reasoning or answer cue.
- **Fail if:** the item can be answered by recalling a definition alone.
- **Fail if:** distractors are implausible or the rubric lacks next teaching moves.

## Variations
- **Exit ticket:** ask for three items on the same misconception at rising difficulty, for end-of-lesson use.
- **Open response:** set `{{ITEM_FORMAT}}` to short answer and request three sample student responses with a code for each.
- **Science:** use a misconception such as "heavier objects fall faster" and require the situation to be a prediction question.

## Safety and limits
This card works with children's learning data: use first names or none, and keep any student work you paste anonymised. The teacher checks the arithmetic and the fit to the curriculum before use; the model's rubric is a draft, not a validated assessment.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
