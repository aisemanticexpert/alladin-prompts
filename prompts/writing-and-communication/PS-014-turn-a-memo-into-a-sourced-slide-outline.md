---
id: PS-014
title: Turn an approved memo into a sourced slide outline
category: Writing and communication
category_slug: writing-and-communication
techniques: [claim mapping, evidence tagging, storyline structure]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MEMO_TEXT, SLIDE_COUNT, AUDIENCE, PRESENTATION_GOAL]
keywords: [one claim per slide, evidence ID, needs source, only, exactly, speaker note]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Writing and communication"
---

# PS-014 · Turn an approved memo into a sourced slide outline

> **Use it when:** you must present a memo as a short deck and want each slide to carry one claim tied to its evidence, with unsupported claims flagged rather than dressed up with invented charts.

**Category:** Writing and communication · **Technique:** Claim mapping, evidence tagging, storyline structure · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved memo, with its sources labelled (for example [S1], [S2]) or a source list at the end.
- The number of slides you are allowed.
- Who is in the room and what decision or action you want from them.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MEMO_TEXT}}` | text | yes | The approved memo with labelled sources |
| `{{SLIDE_COUNT}}` | number | yes | Exact number of slides |
| `{{AUDIENCE}}` | text | yes | Who will watch and what they care about |
| `{{PRESENTATION_GOAL}}` | text | yes | The decision or action wanted |

## The prompt
```xml
<role>
You are a presentation strategist who builds evidence-led decks for decision meetings.
</role>

<objective>
Turn the memo into an outline of exactly {{SLIDE_COUNT}} slides that leads the audience to this goal: {{PRESENTATION_GOAL}}, with every claim tied to its source, because an unsourced number on a slide is the first thing a sceptical audience challenges.
</objective>

<audience>
{{AUDIENCE}}
</audience>

<context>
The memo is approved; the deck must not say more than the memo does. Charts may only use values that appear in the memo.
</context>

<inputs>
<memo_text>{{MEMO_TEXT}}</memo_text>
<slide_count>{{SLIDE_COUNT}}</slide_count>
</inputs>

<method>
1. First, list each claim in the memo with its source label, or "needs source" if none.
2. Then order the claims into a storyline: situation, problem, evidence, recommendation, ask.
3. Then assign one claim per slide, merging or dropping minor claims to fit exactly {{SLIDE_COUNT}} slides.
4. Finally, for each slide, propose a visual idea using only memo values and write a speaker note.
</method>

<constraints>
- Use only claims and numbers from the memo, because the deck must match what was approved.
- Put one claim per slide as a full-sentence headline, so the audience can follow the deck by headlines alone.
- Tag every slide with its evidence ID, or "needs source" when the memo gives none; never create a chart value to fill a gap.
- Keep speaker notes under 60 words, since they are prompts for the speaker, not a script.
</constraints>

<output_format>
1. "Claim map": a table with columns Claim, Source ID (or "needs source").
2. "Slides": for each slide, five lines:
   Slide N - Headline (one-sentence claim)
   Evidence: source ID or "needs source"
   Visual: one idea using memo values only
   Speaker note: under 60 words
   Purpose: situation / problem / evidence / recommendation / ask
3. "Dropped claims": bullets with reasons, or "None".
4. "Before presenting": bullets listing every "needs source" item.
</output_format>

<success_criteria>
Exactly {{SLIDE_COUNT}} slides; every headline is a claim from the memo; every visual uses memo values only; every unsourced claim is tagged and listed in "Before presenting".
</success_criteria>

<if_uncertain>
If the memo has too few claims for the slide count, use a title slide and an agenda or summary slide rather than inventing content, and say so in "Dropped claims". If two sources conflict, put both on the slide and flag it in "Before presenting".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly {{SLIDE_COUNT}} slides" | Twelve slides when seven were allowed |
| "one claim per slide" | Bullet-dump slides with no takeaway |
| "evidence ID" | Unattributed numbers the presenter cannot defend |
| "needs source" | Unsupported claims hidden in polished slides |
| "only claims and numbers from the memo" | Invented chart values or market figures |
| "under 60 words" | Speaker notes that turn into a full script |

## Model tuning
- **Claude:** as written; place a long memo at the top of the user turn. Claude follows the five-line slide skeleton reliably.
- **GPT:** developer message holds the prompt; memo in the user message. For handing to a slide tool, use Structured Outputs with a `json_schema` array of slides (headline, evidence, visual, note, purpose). `reasoning.effort="medium"`.
- **Gemini:** put format and constraints in the system instruction; memo first, then "Based on the memo above, build the outline." Include one example slide block; default temperature.
- **Open-weight:** provide one filled example slide block; state the slide count twice (objective and format), which helps small models hit it.

## Worked example
**Input (filled):** Memo: "Proposal to extend Saturday opening at Brookfield Library. [S1] Footfall counter: Saturday visits averaged 410 in Sept-Oct, highest of any day. [S2] Survey of 220 members: 61% would visit more if open until 17:00. Extending to 17:00 costs about 9,800 per year in staff time [S3 budget sheet]. Neighbouring branches have seen good results from longer hours. Recommendation: pilot 17:00 closing for six months from March." Slides: 5. Audience: library board, cost-conscious. Goal: approve the six-month pilot.

**Output (abridged):**

| Claim | Source ID |
|---|---|
| Saturday averages 410 visits, highest day | S1 |
| 61% of 220 surveyed would visit more | S2 |
| Extension costs about 9,800 per year | S3 |
| Neighbouring branches saw good results | needs source |

Slide 3 - Most surveyed members would visit more with 17:00 closing
Evidence: S2
Visual: single bar showing 61% of 220 respondents
Speaker note: The survey covered 220 members. Sixty-one percent said they would visit more if we stayed open until 17:00. This is stated intent, not measured visits, which is why we propose a pilot.
Purpose: evidence

Before presenting: find a source for "neighbouring branches have seen good results" or drop it.

## Pass / fail checks
- **Pass if:** exactly 5 slides, each with an evidence line.
- **Pass if:** the neighbouring-branches claim is tagged "needs source".
- **Fail if:** any visual uses a number not in the memo.
- **Fail if:** the unsourced claim appears as fact on a slide without a tag.

## Variations
- **Lightning talk:** set slide count to 3 and require the ask on slide 3.
- **Board pack:** add an appendix slide listing all sources with dates.
- **Speaker coaching:** add a section of three likely audience questions per evidence slide, answered only from the memo.

## Safety and limits
Optional. If the memo contains confidential figures, confirm the audience is cleared to see them before building the deck.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
