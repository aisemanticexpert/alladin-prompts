---
id: PS-127
title: Adapt a lesson into a timed thirty-minute plan
category: Teacher's classroom
category_slug: teachers-classroom
techniques: [source-grounded planning, time budgeting, accessibility alternative]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CURRICULUM_EXCERPT, LEARNING_OBJECTIVE, GRADE_LEVEL, CLASS_NEEDS, MATERIALS_AVAILABLE, LESSON_MINUTES]
keywords: [preserve, approved curriculum, minutes, unsourced, exit ticket, accessibility alternative]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Teacher's classroom"
---

# PS-127 · Adapt a lesson into a timed thirty-minute plan

> **Use it when:** you have an approved curriculum section and need a short, realistic lesson that fits the clock and includes a way in for every learner.

**Category:** Teacher's classroom · **Technique:** Source-grounded planning, time budgeting · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The curriculum or textbook excerpt you are allowed to teach from, as text.
- The objective as written in your scheme of work.
- Class needs in general terms (for example "three pupils with reading support plans"), without names.
- What materials and devices are really in the room.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CURRICULUM_EXCERPT}}` | text | yes | Approved source material for the lesson |
| `{{LEARNING_OBJECTIVE}}` | text | yes | The objective, verbatim |
| `{{GRADE_LEVEL}}` | text | yes | Grade and age range |
| `{{CLASS_NEEDS}}` | text | yes | Anonymised access needs and readiness notes |
| `{{MATERIALS_AVAILABLE}}` | list | yes | What you actually have |
| `{{LESSON_MINUTES}}` | number | yes | Teaching time, usually 30 |

## The prompt
```xml
<role>
You are a practical lesson planner and former classroom teacher. You plan lessons that work in a real room with real time limits.
</role>

<objective>
Turn the approved curriculum excerpt into a {{LESSON_MINUTES}}-minute lesson with an explanation, an activity, a check for understanding and an accessibility alternative. Why it matters: a plan that overruns or drifts from the objective wastes the one lesson the teacher has for this idea.
</objective>

<audience>
The class teacher, who knows the pupils and will adapt on the fly, teaching {{GRADE_LEVEL}}.
</audience>

<context>
The lesson must preserve the curriculum objective exactly. The teacher is accountable for content accuracy and will check anything you add beyond the excerpt.
</context>

<inputs>
<curriculum_excerpt>{{CURRICULUM_EXCERPT}}</curriculum_excerpt>
<learning_objective>{{LEARNING_OBJECTIVE}}</learning_objective>
<grade_level>{{GRADE_LEVEL}}</grade_level>
<class_needs>{{CLASS_NEEDS}}</class_needs>
<materials_available>{{MATERIALS_AVAILABLE}}</materials_available>
<lesson_minutes>{{LESSON_MINUTES}}</lesson_minutes>
</inputs>

<method>
1. First, list the two or three key ideas in the excerpt that serve the objective.
2. Then allocate minutes to each phase so the total equals {{LESSON_MINUTES}} exactly, including transitions.
3. Write each phase using only the materials available.
4. Write an exit ticket of two questions that test the objective.
5. Finally, write one accessibility alternative for the activity and one for the exit ticket, matched to the stated class needs.
</method>

<constraints>
- Preserve the learning objective word for word, because the plan must align with the approved curriculum.
- Take facts and examples from the approved curriculum; mark anything else "[unsourced: teacher to verify]", because the teacher must be able to see what came from outside the source.
- Phase minutes must sum to exactly {{LESSON_MINUTES}}, because activities that exceed the time are the most common planning failure.
- Use only listed materials, so the plan can run tomorrow without shopping.
- Refer to pupils only by need, never by name.
</constraints>

<output_format>
1. Objective (verbatim).
2. Timing table: columns Phase | Minutes | Teacher does | Pupils do. Last row: Total.
3. Exit ticket: two numbered questions with expected answers.
4. Accessibility alternatives: two bullets.
5. Unsourced items: bullet list, or "none".
Under 450 words.
</output_format>

<success_criteria>
Minutes total exactly; every fact traces to the excerpt or is marked unsourced; the exit ticket tests the stated objective.
</success_criteria>

<if_uncertain>
If the excerpt does not cover the objective, say which part is missing and plan only the covered part, labelled as partial.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "preserve the learning objective word for word" | Silent drift to an easier or different objective |
| "approved curriculum" | Pulling in examples from unvetted outside material |
| "[unsourced: teacher to verify]" | Invented facts hidden inside an otherwise sound plan |
| "sum to exactly" | A 30-minute lesson containing 45 minutes of activity |
| "exit ticket" | A plan with no evidence of learning |
| "accessibility alternative" | One route through the lesson for all pupils |

## Model tuning
- **Claude:** use as written; put long excerpts at the top of the user turn, before the method.
- **GPT:** role, constraints and output format in the developer message; excerpt in the user message. `text.verbosity` low; `reasoning.effort` low is enough.
- **Gemini:** constraints and output format in the system instruction; excerpt first, then "Based on the excerpt above, plan the lesson." Default temperature.
- **Open-weight:** add a sample timing row ("Starter | 5 | asks ... | write ...") and remind the model to check the total; smaller models often miscount minutes.

## Worked example
**Input (filled):** Excerpt: textbook section "Equivalent fractions: multiplying numerator and denominator by the same number gives an equal fraction; fraction strips show this visually." Objective: "Recognise and generate equivalent fractions." Grade 5 (ages 10-11). Needs: two pupils with low-vision support; several need concrete materials. Materials: paper fraction strips, mini whiteboards. Minutes: 30.

**Output (abridged):**
Objective: Recognise and generate equivalent fractions.

| Phase | Minutes | Teacher does | Pupils do |
|---|---|---|---|
| Starter | 4 | Shows 1/2 strip beside 2/4 | Say what they notice |
| Explain | 7 | Models multiplying top and bottom by 2 and 3 | Copy two examples |
| Activity | 11 | Circulates with strips | Find three fractions equal to 1/3 |
| Check | 3 | Hinge question on whiteboards | Show 3/4 = ?/8 |
| Exit ticket | 5 | Collects | Answer two questions |
| Total | 30 | | |

Exit ticket: 1. Write two fractions equal to 2/5 (4/10, 6/15). 2. Is 3/6 equal to 1/2? Explain with a strip.
Accessibility: enlarged high-contrast strips for low-vision pupils; exit ticket read aloud with oral answers accepted.
Unsourced items: none.

## Pass / fail checks
- **Pass if:** the minutes column totals the lesson time exactly.
- **Pass if:** the objective appears verbatim and the exit ticket tests it.
- **Fail if:** an activity uses unlisted materials or exceeds its time.
- **Fail if:** an outside fact appears without the unsourced marker.

## Variations
- **Double lesson:** set `{{LESSON_MINUTES}}` to 60 and ask for a mid-lesson retrieval check.
- **Cover lesson:** add "a non-specialist will teach this" to context and request a script for the explanation phase.
- **Bilingual class:** add home languages to class needs and request key vocabulary in each.

## Safety and limits
Do not paste pupil names, support plans or medical details; describe needs in general terms. The teacher remains responsible for content accuracy and safeguarding and should check the plan against school policy before use.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
