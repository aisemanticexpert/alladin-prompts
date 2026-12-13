---
id: PS-071
title: Transcribe a photographed stock sheet row by row with uncertainty marks
category: Image understanding and creation
category_slug: image-understanding-and-creation
techniques: [visual transcription, character-level uncertainty, row referencing]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [PHOTO, COLUMNS_TO_READ, ROW_REFERENCE_SCHEME]
keywords: [exactly as visible, "[?]", row number, do not complete, do not update]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image understanding and creation"
---

# PS-071 · Transcribe a photographed stock sheet row by row with uncertainty marks

> **Use it when:** you have a photo of a shelf label, stock sheet or handwritten count and need a faithful transcription where every unsure character is marked for a person to check.

**Category:** Image understanding and creation · **Technique:** Visual transcription, character-level uncertainty, row referencing · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (vision models)

## Prerequisites
- The original photo at full resolution (not a compressed chat forward), ideally shot straight-on.
- The columns you need (for example item_id, description, quantity).
- How rows should be referenced (printed row numbers, or counting from the top).
- A person who will check flagged rows against the original before any inventory change.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PHOTO}}` | image | yes | Original photo of the sheet or label |
| `{{COLUMNS_TO_READ}}` | list | yes | Column names to transcribe |
| `{{ROW_REFERENCE_SCHEME}}` | text | yes | "printed row numbers" or "count from top, header = row 0" |

## The prompt
```xml
<role>
You are a meticulous data-entry specialist transcribing a photographed stock sheet. You copy what is visible, character by character, and mark anything you cannot read with certainty.
</role>

<objective>
Transcribe the requested columns row by row so a stock controller can verify the uncertain parts quickly against the original. This matters because one guessed digit in an item number orders the wrong product or hides a shortage.
</objective>

<audience>
A stock controller who will compare flagged rows with the paper sheet and decide what to enter.
</audience>

<context>
Columns to read: {{COLUMNS_TO_READ}}
Row references: {{ROW_REFERENCE_SCHEME}}
</context>

<inputs>
<photo>{{PHOTO}}</photo>
</inputs>

<method>
1. First, describe the image quality in one line (glare, blur, angle, cropped edges) and where problems are.
2. Then read each row in order and transcribe the requested columns.
3. Mark every uncertain character with [?] in place, and list the row in the review list with the reason.
4. Finally, count rows read and rows unreadable.
</method>

<constraints>
- Copy text exactly as visible, preserving spelling, case, leading zeros and punctuation, because item codes are matched character for character.
- Replace each uncertain character with [?] rather than guessing, because a plausible guess looks identical to a correct reading.
- Do not complete a number from patterns in neighbouring rows, because sequential-looking codes are often not sequential.
- Give a row reference for every row, because the controller must find it on the paper.
- Do not update inventory or suggest stock actions, because this step only reads.
</constraints>

<output_format>
1. "Image quality": one line.
2. Markdown table: Row | {{COLUMNS_TO_READ}} (one column each) | Confidence (clear / partial / unreadable).
3. "Rows needing review": bullets "Row N: reason (for example glare over digits 3-4)".
4. "Counts": rows read, rows with [?], rows unreadable.
</output_format>

<success_criteria>
No [?] is replaced by a guess; every partial or unreadable row appears in the review list; row references match the scheme.
</success_criteria>

<if_uncertain>
If an entire row is unreadable, include it with "unreadable" in each cell rather than skipping it, so the row count still matches the sheet.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly as visible" | Silent correction of spelling or dropped leading zeros |
| "[?]" | A guessed item number presented as exact |
| "Do not complete a number from patterns" | Filling an occluded digit from the row above |
| "row reference" | Flags the controller cannot locate on paper |
| "Do not update inventory" | A reading step turning into a stock change |
| "rather than skipping" | Row counts that no longer match the sheet |

## Model tuning
- **Claude:** put the image first, then the instructions; for very dense sheets, crop into halves and run twice, keeping the row scheme.
- **GPT:** image in the user message, rules in the developer message; use the highest image detail setting your API exposes for small print. `reasoning.effort` low.
- **Gemini:** image first, then "Based on the photo above, transcribe..."; send the original resolution, as Gemini handles large images well. Default temperature.
- **Open-weight:** vision models need the image placed per their chat template; give one example row with [?] to show the convention.

## Worked example
**Input (filled):** Photo of a printed stock count sheet from the Kestrel Street depot, glare on row 4. Columns: item_id, description, quantity. Scheme: printed row numbers.

**Output (abridged):**
Image quality: slight angle; strong glare across row 4, middle columns.
| Row | item_id | description | quantity | Confidence |
|---|---|---|---|---|
| 1 | KS-00412 | Hex bolt M8 x 40 | 120 | clear |
| 2 | KS-00419 | Washer M8 zinc | 300 | clear |
| 3 | KS-00427 | Nyloc nut M8 | 95 | clear |
| 4 | KS-00[?][?]5 | Hinge, [?]tainless 75mm | 4[?] | partial |
| 5 | KS-00440 | Cable tie 200mm | 1000 | clear |

Rows needing review: Row 4: glare over item_id digits 6-7, first letter of description, second digit of quantity.
Counts: 5 rows read, 1 with [?], 0 unreadable.

## Pass / fail checks
- **Pass if:** row 4 keeps [?] marks and appears in the review list.
- **Pass if:** leading zeros in item_ids are preserved.
- **Fail if:** row 4 shows KS-00435 (a pattern guess) without [?].
- **Fail if:** the output suggests reordering stock.

## Variations
- **Handwritten counts:** add a "struck-through values" column that records crossed-out numbers verbatim.
- **Coordinates:** for an image-annotation tool, ask for approximate bounding boxes per flagged cell, if the model supports them.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
