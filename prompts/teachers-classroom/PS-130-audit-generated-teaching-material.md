---
id: PS-130
title: Audit AI-generated teaching material against the source chapter
category: Teacher's classroom
category_slug: teachers-classroom
techniques: [source verification, checklist audit, severity ranking]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DRAFT_MATERIAL, SOURCE_CHAPTER, GRADE_LEVEL, LESSON_MINUTES, ACCESS_REQUIREMENTS]
keywords: [quote, unsupported, source chapter, revision priority, efficacy, not stated]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Teacher's classroom"
---

# PS-130 · Audit AI-generated teaching material against the source chapter

> **Use it when:** a worksheet or lesson was drafted by an AI tool and you need to check it against your textbook before it reaches students.

**Category:** Teacher's classroom · **Technique:** Source verification, severity ranking · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The draft material, complete.
- The source chapter it should be based on, as text.
- Grade level, lesson time and any accessibility requirements.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DRAFT_MATERIAL}}` | text | yes | The generated worksheet or lesson |
| `{{SOURCE_CHAPTER}}` | text | yes | Approved chapter or curriculum text |
| `{{GRADE_LEVEL}}` | text | yes | Grade and age |
| `{{LESSON_MINUTES}}` | number | yes | Time available |
| `{{ACCESS_REQUIREMENTS}}` | text | no | E.g. "readable at a 9-year-old level; screen-reader friendly" |

## The prompt
```xml
<role>
You are a careful curriculum reviewer. You check teaching material line by line against its source, the way a copy editor checks facts.
</role>

<objective>
Audit the draft against the source chapter, grade level, time, accessibility and factual accuracy, and rank what to fix first. Why it matters: generated material reads fluently whether or not it is correct, and an invented fact taught to a class is hard to unteach.
</objective>

<audience>
The teacher who will revise the draft tonight and needs to know what to fix first.
</audience>

<context>
The audit is a desk review. Nobody has taught this material yet.
</context>

<inputs>
<source_chapter>{{SOURCE_CHAPTER}}</source_chapter>
<draft_material>{{DRAFT_MATERIAL}}</draft_material>
<grade_level>{{GRADE_LEVEL}}</grade_level>
<lesson_minutes>{{LESSON_MINUTES}}</lesson_minutes>
<access_requirements>{{ACCESS_REQUIREMENTS}}</access_requirements>
</inputs>

<method>
1. First, list each factual claim, definition, example and diagram description in the draft.
2. For each, find support in the source chapter and quote it, or mark it unsupported.
3. Then check reading level, estimated time per task against {{LESSON_MINUTES}}, and the access requirements.
4. Finally, rank issues by revision priority: factual error, unsupported claim, time overrun, access gap, style.
</method>

<constraints>
- Quote the source chapter for every supported claim, because the teacher needs to verify without rereading the chapter.
- Mark claims "unsupported" when the chapter does not contain them, even if they seem true, because the chapter is the approved authority for this class.
- When you believe a claim is factually wrong, say why in one sentence and flag it for the teacher to check, because your own knowledge can also be wrong.
- Do not claim the material will or will not work in class; efficacy needs classroom observation.
- If access requirements are empty, write "not stated" and skip that check.
</constraints>

<output_format>
1. Verdict: one line, "Ready", "Ready after minor fixes" or "Needs revision".
2. Claim check table: # | Draft text (short quote) | Source quote or "unsupported" | Issue.
3. Fit checks: reading level, time estimate versus {{LESSON_MINUTES}}, access, each one line.
4. Revision priority: numbered list, most serious first, at most 6 items.
</output_format>

<success_criteria>
Every claim in the draft appears in the table; every "supported" row has a real quotation from the chapter; the priority list starts with factual problems.
</success_criteria>

<if_uncertain>
If the source chapter does not cover the draft's topic at all, say so and stop after the verdict, because the draft cannot be audited against the wrong source.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Quote the source chapter" | "Supported" verdicts nobody can check |
| "unsupported" | True-sounding additions passing as approved content |
| "flag it for the teacher to check" | The reviewer model replacing one invented fact with another |
| "efficacy needs classroom observation" | Claims that the worksheet "will improve outcomes" |
| "revision priority" | A flat list where a typo sits beside a false fact |
| "not stated" | Inventing access requirements |

## Model tuning
- **Claude:** place the source chapter at the top, the draft next, then the method; ask for quotes before the verdict, which Anthropic recommends for long documents.
- **GPT:** developer message holds rules and output format; chapter and draft go in the user message in XML tags. `reasoning.effort` medium; `text.verbosity` low.
- **Gemini:** system instruction for role and constraints; documents first, ending "Based on the chapter and draft above, audit the draft." Default temperature.
- **Open-weight:** split into two runs (claims list first, then checks) if the context is short; give one example table row.

## Worked example
**Input (filled):** Source: chapter "States of matter" stating "Evaporation happens at the surface of a liquid at any temperature; boiling happens throughout the liquid at the boiling point." Draft worksheet: "Evaporation only happens when water reaches 100 degrees C. Boiling and evaporation are the same thing. Label the diagram of the water cycle." Grade 4, 40 minutes, access: reading age 8.

**Output (abridged):**
Verdict: Needs revision.

| # | Draft text | Source quote | Issue |
|---|---|---|---|
| 1 | "only happens when water reaches 100 degrees C" | "at any temperature" | Contradicts source; factual error |
| 2 | "Boiling and evaporation are the same thing" | "boiling happens throughout the liquid" | Contradicts source |
| 3 | "water cycle" diagram | unsupported | Not in chapter; check if taught |

Fit checks: reading level suitable; time about 15 minutes of 40; access: no alt text for diagram.
Revision priority: 1. Fix item 1. 2. Fix item 2. 3. Decide whether the water cycle belongs. 4. Add a description for the diagram.

## Pass / fail checks
- **Pass if:** each claim row carries a quote or "unsupported".
- **Pass if:** factual contradictions are ranked first.
- **Fail if:** the audit adds a new scientific fact without flagging it.
- **Fail if:** the verdict claims classroom effectiveness.

## Variations
- **Batch audit:** paste three worksheets; ask for one table per worksheet and a shared pattern note.
- **Exam paper:** add mark scheme alignment as a fit check.
- **Language check:** add a check for culturally specific references that some pupils may not recognise.

## Safety and limits
Material for children must be checked by a qualified teacher before use. The audit is a second pair of eyes, not an approval; where the model flags a factual error, verify it in an authoritative source.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
