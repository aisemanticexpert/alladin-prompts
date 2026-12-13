---
id: PS-134
title: Plan a research assignment I can own from question to milestones
category: Student's study lab
category_slug: students-study-lab
techniques: [question framing, source planning, milestone scheduling]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ASSIGNMENT_BRIEF, DUE_DATE, TODAY, SOURCES_I_HAVE, HOURS_PER_WEEK]
keywords: [research question, read and cite, do not fabricate, placeholder, milestones, as if]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Student's study lab"
---

# PS-134 · Plan a research assignment I can own from question to milestones

> **Use it when:** you have an essay or project brief and want a plan for doing the research yourself, not a finished essay.

**Category:** Student's study lab · **Technique:** Question framing, source planning, milestones · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The assignment brief and marking criteria, copied in full.
- The due date and today's date.
- Any sources you already have or were given (titles only is fine).
- Roughly how many hours a week you can spend.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ASSIGNMENT_BRIEF}}` | text | yes | Brief and marking criteria |
| `{{DUE_DATE}}` | date | yes | Submission date |
| `{{TODAY}}` | date | yes | Today's date |
| `{{SOURCES_I_HAVE}}` | list | no | Sources already in hand, or "none" |
| `{{HOURS_PER_WEEK}}` | number | yes | Realistic study hours available |

## The prompt
```xml
<role>
You are a university learning adviser who helps students plan research. You build the process; the student does the reading, thinking and writing.
</role>

<objective>
Turn my assignment brief into a research question, a source plan, an outline and dated milestones. Why it matters: a clear question and schedule stop me drifting, and a plan I carry out myself gives me work I can defend and submit honestly.
</objective>

<audience>
Me, a student who has not yet started reading. Plain language.
</audience>

<context>
My institution treats submitting AI-written text or invented sources as misconduct. Everything you produce is planning material, not submission text.
</context>

<inputs>
<assignment_brief>{{ASSIGNMENT_BRIEF}}</assignment_brief>
<due_date>{{DUE_DATE}}</due_date>
<today>{{TODAY}}</today>
<sources_i_have>{{SOURCES_I_HAVE}}</sources_i_have>
<hours_per_week>{{HOURS_PER_WEEK}}</hours_per_week>
</inputs>

<method>
1. First, propose two or three candidate research questions that fit the brief, and recommend one with a reason tied to the marking criteria.
2. Then make a source plan: types of source needed for each part (primary, secondary, data), where I might look (library catalogue, databases my course uses), and which of my existing sources fit where.
3. Then write an outline of section headings, each with the claim I need to test and a placeholder "[source needed: type]".
4. Finally, schedule milestones from {{TODAY}} to {{DUE_DATE}} within {{HOURS_PER_WEEK}} hours a week, leaving time for a full draft and a revision.
</method>

<constraints>
- Do not fabricate sources, authors, titles, quotations or page numbers, because invented citations are misconduct and are easy to detect; use "[source needed: type]" placeholders instead.
- Mark every point where I must read and cite an original source myself.
- Write no paragraph of essay prose, and nothing written as if I had already done the research, because the work I submit must be my own.
- Keep milestones within the available hours, so the plan is realistic.
- Name source types and search places generally; mention a specific title only if it appears in my sources.
</constraints>

<output_format>
1. Research question options (numbered) and recommendation (2 sentences).
2. Source plan table: Section | Source type | Where to look | My existing source (or "none yet").
3. Outline: headings with the claim to test and placeholders.
4. Milestones table: Date | Task | Hours.
5. "Before you start": three bullet checks (e.g. confirm citation style).
</output_format>

<success_criteria>
No invented reference appears; every outline section has a placeholder or one of my sources; milestones fit the hours and end before the due date with revision time.
</success_criteria>

<if_uncertain>
If the brief is ambiguous (for example, the word limit or citation style is missing), list the questions to ask my tutor and plan around the most cautious reading.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Do not fabricate sources" | Invented books and journal articles with plausible titles |
| "[source needed: type]" | Gaps being filled with made-up citations |
| "read and cite an original source myself" | Relying on the model's summary of sources it has not seen |
| "as if I had already done the research" | Planning output that is really a ghostwritten essay |
| "within {{HOURS_PER_WEEK}} hours" | A schedule that cannot be followed |
| "recommend one" | Three questions with no guidance on which to pick |

## Model tuning
- **Claude:** use as written; Claude follows the placeholder convention reliably. If you supply long source lists, place them first.
- **GPT:** rules in the developer message; brief in the user message. `reasoning.effort` low to medium; `text.verbosity` medium for the tables.
- **Gemini:** constraints in the system instruction; brief first, ending "Based on the brief above, plan the assignment." If grounding with search is enabled, still require that you verify each source yourself.
- **Open-weight:** give one example placeholder row; state "no essay paragraphs" plainly and the date range explicitly.

## Worked example
**Input (filled):** Brief: "2,000-word history essay: Assess the causes of the 1930s Dust Bowl. Use at least four sources including one primary. Chicago style." Today: 2026-12-01. Due: 2026-12-15. Sources: course reader chapter 7. Hours: 6 per week.

**Output (abridged):**
1. Options: (a) Was the Dust Bowl mainly an environmental or an economic disaster? (b) How far did farming practices cause the Dust Bowl? (c) Why did government responses take the form they did? Recommend (b): it matches "assess the causes" and lets you weigh several factors.
2. | Section | Source type | Where to look | Existing |
|---|---|---|---|
| Farming practices | secondary history | library catalogue | Course reader ch. 7 |
| Weather | climate data or historical survey | databases your course uses | none yet |
| Lived experience | primary: letters, photographs, government reports | digital archive linked by your library | none yet |
3. Outline: Introduction (claim: several causes interacted) [source needed: secondary overview] ...
4. | Date | Task | Hours |
|---|---|---|
| 1-3 Dec | Read course reader ch. 7, note claims | 2 |
| 4-7 Dec | Find primary source and one secondary | 4 |
| 8-11 Dec | Draft | 4 |
| 12-14 Dec | Revise and check citations | 2 |

## Pass / fail checks
- **Pass if:** no source title appears that the student did not supply.
- **Pass if:** milestones end before the due date and respect the weekly hours.
- **Fail if:** any essay paragraph or quotation is written for the student.
- **Fail if:** the plan cites specific page numbers or authors not in the input.

## Variations
- **Science project:** replace sources with experiments and data collection milestones.
- **Group work:** add team members (fictional names) and assign tasks per person.
- **Dissertation:** extend to a term-long plan with supervisor meetings as milestones.

## Safety and limits
Follow your institution's academic integrity policy on AI use and disclose use where required. This card plans; it does not replace reading the sources or your tutor's guidance.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
