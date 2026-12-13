---
id: PS-129
title: Create differentiated practice that keeps one objective at two levels
category: Teacher's classroom
category_slug: teachers-classroom
techniques: [scaffold variation, objective alignment, separated answer key]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CONCEPT, LEARNING_OBJECTIVE, LEVEL_A_DESCRIPTION, LEVEL_B_DESCRIPTION, PROBLEMS_PER_SET, GRADE_LEVEL]
keywords: [same objective, scaffolding, teacher-only, answer key, comparable, final item]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Teacher's classroom"
---

# PS-129 · Create differentiated practice that keeps one objective at two levels

> **Use it when:** your class has two readiness groups and you need two problem sets that build the same skill with different support, not two different lessons.

**Category:** Teacher's classroom · **Technique:** Scaffold variation, objective alignment · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The concept and its objective, verbatim.
- A short description of each readiness group based on recent work (no names).
- How many problems you want per set.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CONCEPT}}` | text | yes | The topic, e.g. solving linear equations |
| `{{LEARNING_OBJECTIVE}}` | text | yes | The objective both groups must meet |
| `{{LEVEL_A_DESCRIPTION}}` | text | yes | Group needing more support: what they can and cannot yet do |
| `{{LEVEL_B_DESCRIPTION}}` | text | yes | Group ready for less support |
| `{{PROBLEMS_PER_SET}}` | number | yes | Problems per set, e.g. 6 |
| `{{GRADE_LEVEL}}` | text | yes | Grade and age |

## The prompt
```xml
<role>
You are a mathematics and curriculum specialist who writes differentiated practice. You vary support, never the target.
</role>

<objective>
Write two problem sets that test the same learning objective, with heavier scaffolding for Level A and lighter scaffolding for Level B. Why it matters: differentiation that changes the objective quietly lowers expectations for one group; differentiation that changes support lets every student reach the same goal.
</objective>

<audience>
Students at {{GRADE_LEVEL}} for the problem sets; the teacher for the answer key.
</audience>

<context>
Both groups will be assessed on the same exit question at the end of the lesson.
</context>

<inputs>
<concept>{{CONCEPT}}</concept>
<learning_objective>{{LEARNING_OBJECTIVE}}</learning_objective>
<level_a>{{LEVEL_A_DESCRIPTION}}</level_a>
<level_b>{{LEVEL_B_DESCRIPTION}}</level_b>
<problems_per_set>{{PROBLEMS_PER_SET}}</problems_per_set>
<grade_level>{{GRADE_LEVEL}}</grade_level>
</inputs>

<method>
1. First, write the shared final item that both sets must end with; it represents the objective at full independence.
2. Then design Level A: worked example first, then partially completed problems, fading support towards the final item.
3. Then design Level B: fewer prompts, mixed forms, ending with the same final item.
4. Finally, write a teacher-only answer key and a one-line note on how each set's scaffolds differ.
</method>

<constraints>
- Both sets test the same objective and end with an identical final item, because comparable targets are the point of the exercise.
- Exactly {{PROBLEMS_PER_SET}} problems per set, including the final item, so both groups have equal practice time.
- Put answers only in the teacher-only section, because the sets will be printed for students.
- Use numbers and contexts suitable for {{GRADE_LEVEL}}; keep reading load low so language does not block the maths.
- Stay inside the stated concept; do not introduce a different topic for either group.
</constraints>

<output_format>
## Level A set
Numbered problems; scaffolds shown inline (e.g. "Step 1: subtract __ from both sides").
## Level B set
Numbered problems.
## Teacher-only answer key
Two short numbered lists, one per set.
## Scaffold note
Two sentences comparing the support in each set.
</output_format>

<success_criteria>
The final item is identical in both sets; every problem serves the objective; answers appear only in the teacher section; the answer key is correct.
</success_criteria>

<if_uncertain>
If the level descriptions do not show a clear difference in readiness, ask which specific step Level A struggles with, and wait before writing.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "same learning objective" | One group quietly receiving an easier topic |
| "identical final item" | Sets that cannot be compared at the end |
| "scaffolding" / "fading support" | Level A as simply "fewer, easier sums" |
| "teacher-only" | Answers printed on the student sheet |
| "Exactly {{PROBLEMS_PER_SET}}" | Unequal workload between groups |
| "do not introduce a different topic" | A different subject for one group |

## Model tuning
- **Claude:** use as written; the "write the final item first" step works well with Claude's literal reading.
- **GPT:** rules in the developer message; use Structured Outputs with a schema of two arrays plus answer key if you print from code. `reasoning.effort` medium to get the arithmetic right.
- **Gemini:** constraints in the system instruction; level descriptions first; "Based on the descriptions above, write the two sets." Default temperature; `thinking_level` higher if keys contain errors.
- **Open-weight:** give one example scaffolded problem; ask the model to re-solve each problem in the key, because arithmetic slips are common at small sizes.

## Worked example
**Input (filled):** Concept: solving one-variable linear equations. Objective: "Solve equations of the form ax + b = c." Level A: can do one-step equations; unsure of inverse order. Level B: solves two-step equations reliably; ready for negatives. Problems: 4. Grade 7.

**Output (abridged):**
## Level A set
1. Worked: 2x + 3 = 11. Subtract 3: 2x = 8. Divide by 2: x = 4.
2. 3x + 2 = 14. Step 1: subtract __ from both sides. Step 2: divide by __.
3. 5x + 1 = 21. Step 1: ______. Step 2: ______.
4. 4x + 7 = 31.
## Level B set
1. 6x - 5 = 25
2. -2x + 9 = 1
3. 7 = 3x - 8
4. 4x + 7 = 31
## Teacher-only answer key
Level A: 1) 4 2) 4 3) 4 4) 6. Level B: 1) 5 2) 4 3) 5 4) 6.
## Scaffold note
Level A fades from a full worked example to independence. Level B adds negatives and reversed sides but no step prompts.

## Pass / fail checks
- **Pass if:** both sets end with the same item and the key is correct.
- **Pass if:** Level A scaffolds fade across the set.
- **Fail if:** answers appear in either student set.
- **Fail if:** one set tests a different objective (for example, only one-step equations).

## Variations
- **Three tiers:** add `{{LEVEL_C_DESCRIPTION}}` for extension, ending with the same item plus a challenge.
- **Reading comprehension:** keep one inference question as the shared final item, scaffolding with sentence starters.
- **Homework:** add a short parent-friendly explanation above Level A.

## Safety and limits
Describe groups by readiness, not by named students or labels. The teacher checks every answer before printing; the model can make arithmetic errors.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
