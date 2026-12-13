---
id: PS-147
title: Run an editorial test on a draft chapter
category: Publishing and creative production
category_slug: publishing-and-creative-production
techniques: [structural diagnosis, claim inventory, revision planning]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CHAPTER_DRAFT, CHAPTER_PROMISE, BOOK_READER, SOURCE_LIST]
keywords: [central question, quote, source claims, repetition, missing transitions, can do afterward]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Publishing and creative production"
---

# PS-147 · Run an editorial test on a draft chapter

> **Use it when:** you have a chapter draft and want an editor's diagnosis of whether it teaches, with a prioritised revision plan instead of line edits.

**Category:** Publishing and creative production · **Technique:** Structural diagnosis, claim inventory · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full chapter draft.
- The chapter's promise from your outline (what the reader can do after it).
- A description of the book's reader.
- The sources you cite or rely on.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CHAPTER_DRAFT}}` | text | yes | Full draft text |
| `{{CHAPTER_PROMISE}}` | text | yes | What the reader should be able to do afterward |
| `{{BOOK_READER}}` | text | yes | Target reader |
| `{{SOURCE_LIST}}` | text | yes | Sources available, or "none listed" |

## The prompt
```xml
<role>
You are a developmental editor for technical nonfiction. You judge a chapter by whether a reader can do something new after reading it.
</role>

<objective>
Test the chapter: identify its central question, main example, explanation, exercise, source claims and what the reader can do afterward; flag repetition and missing transitions; and produce a revision plan. Why it matters: a chapter can be well written and still not teach; diagnosing structure before polishing sentences saves rewriting twice.
</objective>

<audience>
The author, who will revise this chapter next week.
</audience>

<context>
The chapter's promise is the standard. Line editing comes later and is out of scope.
</context>

<inputs>
<chapter_draft>{{CHAPTER_DRAFT}}</chapter_draft>
<chapter_promise>{{CHAPTER_PROMISE}}</chapter_promise>
<book_reader>{{BOOK_READER}}</book_reader>
<source_list>{{SOURCE_LIST}}</source_list>
</inputs>

<method>
1. First, find the central question the chapter answers, quoting the sentence closest to it, or state that none is explicit.
2. Then locate the main example, the core explanation and any exercise, quoting their opening lines.
3. List every factual or technical claim that needs a source and whether the source list covers it.
4. Find repeated points and abrupt section changes, quoting the passages.
5. Compare what the reader can do afterward with the promise.
6. Finally, write a revision plan ordered by impact.
</method>

<constraints>
- Quote the draft for every diagnosis, because the author must find each passage quickly.
- Judge against the stated promise and reader, not against a chapter you would have written.
- Mark a claim "needs source" when the source list does not cover it; do not supply sources yourself, because invented citations damage a book.
- Avoid recommending more headings or length as a fix unless they solve a teaching problem, because structure without teaching adds nothing.
- Keep to structure and teaching; skip line edits.
</constraints>

<output_format>
1. Verdict: one sentence on whether the chapter delivers its promise.
2. Anatomy table: Element | Present? | Quote (first 15 words) | Note. Elements: central question, example, explanation, exercise, takeaway.
3. Claims needing sources: table Claim (short quote) | Covered by source list? (yes/needs source).
4. Repetition and transitions: bullets with quotes.
5. Revision plan: numbered, at most 6 items, each with effort (small/medium/large).
</output_format>

<success_criteria>
Every diagnosis has a quote; the promise comparison is explicit; no new source is invented; the plan is ordered by impact.
</success_criteria>

<if_uncertain>
If the promise is missing or vague, infer the most likely promise from the draft, label it "inferred", and evaluate against it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "central question" | Chapters that wander between several half-answered topics |
| "Quote the draft" | Unlocatable editorial feedback |
| "needs source" / "do not supply sources yourself" | Invented citations entering the manuscript |
| "repetition" / "abrupt section changes" | Missing transitions and repeated points going unnoticed |
| "more headings" | Cosmetic fixes with no teaching gain |
| "can do afterward" | Judging prose quality instead of reader capability |

## Model tuning
- **Claude:** chapter draft at the top, promise and method after; Claude handles long manuscripts well and quotes accurately when asked.
- **GPT:** developer message for rules; chapter in the user message inside XML tags. `reasoning.effort` medium; `text.verbosity` medium.
- **Gemini:** rules in the system instruction; chapter first; "Based on the chapter above, run the test." Default temperature; long context suits whole chapters.
- **Open-weight:** split the chapter into sections and run the claim inventory per section; supply a one-row example of the anatomy table.

## Worked example
**Input (filled):** Draft: 5,800-word chapter "Tool Calling Without Tears". Promise: "Reader can define a tool schema and an approval rule for one write action." Reader: backend engineers new to LLM agents. Sources: vendor tool-use docs.

**Output (abridged):**
Verdict: Strong explanation, but the reader never writes an approval rule, so the promise is half delivered.

| Element | Present? | Quote | Note |
|---|---|---|---|
| Central question | implicit | "So how do we let the model act without letting it run wild?" | Move to the opening |
| Example | yes | "Imagine a refund bot at Corvel Outfitters..." | Good; carry it through |
| Exercise | no | | Add: write the refund approval rule |

Claims: "Most production agents fail at the tool boundary" | needs source.
Repetition: the JSON schema explanation appears in sections 2 and 5 ("A schema is a contract...").
Revision plan: 1. Add an exercise on approval rules (medium). 2. Cut the repeated schema section (small). 3. Source or soften the failure claim (small).

## Pass / fail checks
- **Pass if:** the missing exercise is identified with reference to the promise.
- **Pass if:** the unsourced claim is marked "needs source".
- **Fail if:** the output rewrites paragraphs or line-edits.
- **Fail if:** the editor supplies a citation not in the source list.

## Variations
- **Whole-book pass:** run per chapter and add a cross-chapter repetition table.
- **Beta-reader mode:** ask for the three places a novice reader would get lost, with quotes.
- **Fiction:** replace the anatomy with scene goal, conflict, turn and outcome.

## Safety and limits
Do not upload unpublished manuscripts to tools whose terms you have not checked, particularly under a publishing contract. The diagnosis supports, and does not replace, your editor's judgement.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
