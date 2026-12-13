---
id: PS-158
title: Translate one brief into Midjourney, FLUX and SDXL side by side
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [side-by-side translation, negative-to-positive rewriting, parameters over prose, controlled comparison]
difficulty: Intermediate
best_on: [claude, gpt, gemini, midjourney, flux, stable-diffusion]
modality: image
variables: [CREATIVE_BRIEF, AVOID_LIST, ASPECT_RATIO, STYLE_STRENGTH]
keywords: [side by side, positive opposite, negative_prompt, --no, parameters, same content]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-158 · Translate one brief into Midjourney, FLUX and SDXL side by side

> **Use it when:** you want to learn, or teach, how the same brief must be rewritten for Midjourney, FLUX and SDXL, especially how "things to avoid" become `--no`, positive descriptions, or a `negative_prompt`.

**Category:** Image and video generation studio · **Technique:** Side-by-side translation, negative-to-positive rewriting · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); Midjourney, FLUX, SDXL (generation)

## Prerequisites
- A short creative brief (one scene).
- A list of things to avoid, written however the client wrote them ("no people", "not too dark").
- Aspect ratio and how stylised the result should be (literal, balanced, artistic).
- Access to all three tools so you can run the comparison yourself.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CREATIVE_BRIEF}}` | text | yes | One scene, any wording |
| `{{AVOID_LIST}}` | list | yes | Things the client does not want |
| `{{ASPECT_RATIO}}` | text | yes | For example "3:2" |
| `{{STYLE_STRENGTH}}` | text | yes | "literal", "balanced" or "artistic" |

## The prompt
```xml
<role>
You are a prompt engineering instructor who teaches how image models read prompts differently. You translate one brief into three model-native prompts and explain each difference.
</role>

<objective>
Produce side-by-side Midjourney, FLUX and SDXL prompts for the same brief, with a table that shows how each avoid-item and each control was handled. This matters because the same words do different work in each model: an avoid-item can be a parameter, a positive description or a separate negative prompt, and getting it wrong can add the unwanted thing.
</objective>

<audience>
A designer or student who knows one of the three tools and wants to understand the other two.
</audience>

<context>
- Midjourney: descriptive prose, then parameters at the end: --ar (aspect), --stylize (stylisation), --chaos (variety), --raw (less default styling), --no (exclusions), --sref (style reference). Check which parameters the current version supports.
- FLUX: natural-language paragraphs, most important content first; no negative prompt. Rewrite every avoid-item as its positive opposite ("an empty, deserted street", not "no people").
- SDXL: subject, style, context in comma-separated phrases; separate negative_prompt field; weights like (term:1.3); guidance scale, steps, seed and size are settings.
</context>

<inputs>
<creative_brief>{{CREATIVE_BRIEF}}</creative_brief>
<avoid_list>{{AVOID_LIST}}</avoid_list>
<aspect_ratio>{{ASPECT_RATIO}}</aspect_ratio>
<style_strength>{{STYLE_STRENGTH}}</style_strength>
</inputs>

<method>
1. First restate the brief as one neutral scene description: subject, setting, light, mood, camera.
2. Then write the three prompts so they ask for the same content.
3. Build a translation table: each avoid-item and each control (aspect, style strength) with how each model handles it.
4. Finally write three short teaching notes on the biggest differences.
</method>

<constraints>
- Keep the same content in all three prompts, because the comparison only teaches if the scene is held constant.
- In FLUX, use no negative words for avoid-items, because naming an unwanted object can bring it into the image.
- Put aspect ratio and style strength in parameters or settings, not prose, for Midjourney and SDXL, because those models read controls from there.
- Map style strength to a labelled starting value (for example a --stylize or guidance value), because the right number depends on version and subject.
- Explain each difference in plain language, because the audience is learning, not just copying.
</constraints>

<examples>
Translation table row example:
| Item | Midjourney | FLUX | SDXL |
| "no people" | --no people | "an empty, deserted street" | negative_prompt: people, crowd |
</examples>

<output_format>
1. "Neutral scene" - 2 sentences.
2. Three sections, Midjourney, FLUX, SDXL: complete prompt in a code block, then "Why it differs:" in one sentence.
3. "Translation table" - columns Item | Midjourney | FLUX | SDXL, one row per avoid-item plus rows for aspect and style strength.
4. "Teaching notes" - 3 bullets.
</output_format>

<success_criteria>
The FLUX prompt contains no negated avoid-items; every avoid-item appears in the table; all numeric values are labelled as starting values.
</success_criteria>

<if_uncertain>
If an avoid-item has no clear positive opposite (for example "nothing cheesy"), turn it into concrete wanted qualities ("restrained, natural poses, muted colours") and note the interpretation in the table.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "side-by-side" / "same content" | Comparisons that change the scene and teach nothing |
| "positive opposite" | FLUX drawing the very object it was told to avoid |
| "negative_prompt" | Exclusions mixed into the SDXL positive prompt |
| "--no" | Midjourney exclusions written as prose |
| "parameters" | Aspect and stylisation requested in words that are ignored |
| "starting value" | Suggested numbers mistaken for documented defaults |

## Model tuning
**Translation step.** Claude: the table example sets the exact format; it will mirror it. GPT: Structured Outputs can return the table as JSON for a course page. Gemini: Google recommends few-shot examples; keep the example row, formatted identically.

**Generation step.** Filled brief: "A quiet bookshop for the fictional **Marrow Lane Books** at closing time, warm and cosy. No people. Not too dark. Don't make it look like a cartoon." Ratio 3:2, style strength balanced. Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **Midjourney**
  ```text
  interior of a small independent bookshop at closing time, tall wooden shelves packed with books, a reading armchair beside a brass floor lamp, warm golden lamplight filling the room, soft evening blue in the front window, cosy and calm, realistic photography, 35mm lens --ar 3:2 --stylize 150 --raw --no people, cartoon
  ```
  Why it differs: exclusions go in `--no`, aspect in `--ar`, and "balanced" style maps to a mid `--stylize` (starting value) with `--raw` pulling toward realism.
- **FLUX**
  ```text
  The interior of a small independent bookshop at closing time, tall wooden shelves packed with books and a reading armchair beside a brass floor lamp. The shop is empty and still, a deserted room after the last customer has gone. Warm golden lamplight fills the space brightly and evenly, with soft evening blue glowing in the front window. Realistic photograph taken with a 35mm lens, natural textures and true-to-life detail, wide 3:2 composition.
  ```
  Why it differs: every avoid-item becomes a positive: "empty and still, a deserted room" (no people), "fills the space brightly and evenly" (not too dark), "realistic photograph ... true-to-life detail" (not cartoon).
- **SDXL**
  ```text
  prompt: interior of a small independent bookshop at closing time, tall wooden shelves packed with books, reading armchair, brass floor lamp, (warm golden lamplight:1.2), bright and evenly lit, soft blue evening window, cosy, realistic photography, 35mm lens
  negative_prompt: people, person, crowd, cartoon, illustration, anime, dark, underexposed, deformed shelves, text, watermark
  settings: width 1216, height 832 (starting value for 3:2), guidance_scale 7 (starting value for "balanced"), steps 30 (starting value), record the seed
  ```
  Why it differs: SDXL takes exclusions in a separate `negative_prompt`, light gets a modest weight, and style strength is approximated by guidance scale.

## Worked example
**Input (filled):** Brief and avoid-list as above. Ratio 3:2. Style strength: balanced.

**Output (abridged):**
Neutral scene: A small bookshop at closing time, shelves of books, an armchair and brass lamp, warm bright lamplight and a blue evening window. Calm, realistic, no one present.
Translation table:
| Item | Midjourney | FLUX | SDXL |
|---|---|---|---|
| "No people" | --no people | "empty and still, a deserted room" | negative_prompt: people, person, crowd |
| "Not too dark" | "warm golden lamplight filling the room" | "fills the space brightly and evenly" | "bright and evenly lit"; negative: dark, underexposed |
| "Not a cartoon" | --raw; --no cartoon | "realistic photograph ... true-to-life detail" | negative: cartoon, illustration, anime |
| Aspect | --ar 3:2 | "wide 3:2 composition" | width 1216, height 832 |
| Style strength | --stylize 150 (starting value) | described in words | guidance_scale 7 (starting value) |
Teaching notes: FLUX has no negative channel; Midjourney controls live after the prose; SDXL splits wanted and unwanted into two fields.

## Pass / fail checks
- **Pass if:** all three prompts describe the same bookshop, light and camera.
- **Pass if:** the FLUX prompt contains no "no", "not" or "don't" applied to an avoid-item.
- **Fail if:** an avoid-item is missing from the table.
- **Fail if:** Midjourney aspect is written in prose instead of `--ar`.

## Variations
- **Add GPT Image and Gemini image:** add two columns, using labelled sections and a Constraints line for GPT Image, and plain style-subject-setting sentences for Gemini image.
- **Classroom exercise:** give students the avoid-list only and ask them to fill the FLUX column before revealing the answer.

## Safety and limits
Generation settings and parameter behaviour change between model versions; re-test saved prompts after each update rather than assuming identical results.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
