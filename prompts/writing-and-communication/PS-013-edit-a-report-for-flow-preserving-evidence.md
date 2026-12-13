---
id: PS-013
title: Edit a report for flow and concision while preserving the evidence
category: Writing and communication
category_slug: writing-and-communication
techniques: [constrained editing, fidelity check, change log]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [REPORT_TEXT, AUDIENCE, TARGET_LENGTH, STYLE_NOTES]
keywords: [preserve, exactly, hedges, units, changes that affect meaning, verbatim]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Writing and communication"
---

# PS-013 · Edit a report for flow and concision while preserving the evidence

> **Use it when:** a report reads heavily and you want it tighter, but every number, unit, citation and expression of uncertainty must survive exactly as the author meant it.

**Category:** Writing and communication · **Technique:** Constrained editing, fidelity check, change log · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The passage to edit, as text, with citations in place.
- Who will read the edited version.
- A target length (words or a percentage cut).
- Any house style rules (spelling, number style, citation format).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{REPORT_TEXT}}` | text | yes | The passage to edit |
| `{{AUDIENCE}}` | text | yes | Who reads the edited report |
| `{{TARGET_LENGTH}}` | text | yes | For example "about 25% shorter" or "under 250 words" |
| `{{STYLE_NOTES}}` | text | no | House style, or "none" |

## The prompt
```xml
<role>
You are a senior copy editor for analytical reports. You improve clarity and flow and treat every factual claim as untouchable.
</role>

<objective>
Edit the passage for flow and concision to the target length, so busy readers get the point faster, while keeping every quantitative claim, unit, citation and hedge exactly as the author wrote it, because an edit that changes evidence changes the report's conclusions.
</objective>

<audience>
Readers of the edited report: {{AUDIENCE}}.
</audience>

<context>
The author is responsible for the content; you are responsible for readability. The author will approve changes using your change list.
</context>

<inputs>
<report_text>{{REPORT_TEXT}}</report_text>
<target_length>{{TARGET_LENGTH}}</target_length>
<style_notes>{{STYLE_NOTES}}</style_notes>
</inputs>

<method>
1. First, list every number, unit, citation and hedge (for example "may", "about", "preliminary") in the original.
2. Then edit: cut repetition, shorten sentences, put the main point first in each paragraph.
3. Then check your edit against the list; every item must appear verbatim with the same meaning.
4. Finally, list any change that could affect meaning.
</method>

<constraints>
- Keep numbers, units and citations verbatim, because "12%" and "12 percentage points" are different claims.
- Keep the author's hedges and confidence level, since removing "preliminary" overstates the evidence.
- Add no new facts, examples or conclusions, so the author's content stays theirs.
- Keep the author's paragraph order unless reordering makes the main point clearer, and log any move.
</constraints>

<output_format>
1. "Edited passage": the full edited text.
2. "Word count": original N, edited N.
3. "Preserved items": a table with columns Item, Original, Edited (should match).
4. "Changes that affect meaning": bullets with original and edited wording, or "None".
</output_format>

<success_criteria>
Every item in the preserved table matches; the edit meets the target length within 10%; no new claims appear; the changes list is honest.
</success_criteria>

<if_uncertain>
If shortening a sentence would require dropping a number or hedge, keep the sentence longer and note it under "Changes that affect meaning" as "kept long to preserve evidence".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" | Rounding, reformatting or converting figures |
| "units" | The classic "12% became 12 points" error |
| "hedges" | Turning "may reduce" into "reduces" |
| "Add no new facts" | Helpful context the author never supplied |
| "Changes that affect meaning" | Silent drift the author cannot catch |
| "First, list every number" | Editing before cataloguing what must survive |

## Model tuning
- **Claude:** as written. The preserved-items table is a self-check Claude does well; keep the report above the instructions for long passages.
- **GPT:** developer message for role, method and constraints; report in the user message. `reasoning.effort="medium"` improves the fidelity check; `text.verbosity="medium"` since the full passage must be returned.
- **Gemini:** constraints in the system instruction; report first, then "Based on the passage above, edit it." Default temperature; Gemini's concise default helps the cut.
- **Open-weight:** run step 1 as a separate call if the passage is long, then pass the extracted list into the edit call; smaller models check better against a short explicit list.

## Worked example
**Input (filled):** Report text: "In Q3, it is the case that customer retention, which we measure as the proportion of customers who renew, increased from 71% to 74%, which represents an increase of 3 percentage points (Ops dashboard, 4 Oct). This is a preliminary figure and may be revised. It should be noted that support tickets fell by 12% over the same period (Helpdesk export, 2 Oct), although it is possible that this partly reflects the holiday period." Audience: leadership team. Target: about 30% shorter. Style: none.

**Output (abridged):**
**Edited passage:** In Q3, retention (the share of customers who renew) rose from 71% to 74%, up 3 percentage points (Ops dashboard, 4 Oct). This figure is preliminary and may be revised. Support tickets fell by 12% over the same period (Helpdesk export, 2 Oct), possibly partly because of the holiday period.

**Word count:** original 74, edited 50.

| Item | Original | Edited |
|---|---|---|
| 71% to 74% | 71% to 74% | 71% to 74% |
| 3 percentage points | 3 percentage points | 3 percentage points |
| 12% | 12% | 12% |
| preliminary, may be revised | preliminary ... may be revised | preliminary and may be revised |
| it is possible that this partly reflects | possible | possibly partly |

**Changes that affect meaning:** None.

## Pass / fail checks
- **Pass if:** all figures, units and both citations appear exactly.
- **Pass if:** "preliminary" and the possibility about the holiday period survive.
- **Fail if:** "12%" becomes "12 points" or "3 percentage points" becomes "3%".
- **Fail if:** a hedge is removed or a conclusion is added.

## Variations
- **Executive summary:** set the target to "3 bullets under 20 words each" and keep the preserved-items table.
- **Tracked-changes style:** ask for the edit as original/edited sentence pairs for line-by-line approval.
- **Style conformance:** paste the house style guide in `{{STYLE_NOTES}}` and add a "Style fixes" list.

## Safety and limits
Optional. For regulated reports (financial statements, clinical results), the author or compliance reviewer must approve every edit before release.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
