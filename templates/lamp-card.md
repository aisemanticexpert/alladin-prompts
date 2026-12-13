---
id: PS-001
title: Compare two purchases on the facts you supplied
category: Everyday decisions
category_slug: everyday-decisions
techniques: [grounded comparison, explicit unknowns]
difficulty: Beginner            # Beginner | Intermediate | Advanced
best_on: [claude, gpt, gemini, open-weight]   # allowed: claude, gpt, gemini, open-weight, midjourney, flux, stable-diffusion, gpt-image, gemini-image, veo, sora, runway, realtime-voice, tts
modality: text                  # text | image | video | audio | multimodal
variables: [OPTION_A, OPTION_B, BUDGET, PRIORITIES, OWNERSHIP_YEARS]
keywords: [only, unknown, quoting, claimed, recommend one]
completeness_score: 22          # honest self-score, 0-24, must be >= 20
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-001 · Compare two purchases on the facts you supplied

> **Use it when:** one sentence.

**Category:** ... · **Technique:** ... · **Difficulty:** ... · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
Bullets: what the user gathers before running it.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OPTION_A}}` | text | yes | ... |

## The prompt
```xml
<role>...</role>
<objective>... (include WHY it matters)</objective>
<audience>...</audience>
<context>...</context>                (may be short; omit only if truly empty and say so in <inputs>)
<inputs>
<option_a>{{OPTION_A}}</option_a>
...
</inputs>
<method>1. First ... 2. Then ... 3. Finally ...</method>
<constraints>- each with its reason ("because ...")</constraints>
<examples>...</examples>              (include when format is non-obvious; otherwise omit tag)
<output_format>exact shape, lengths, sections</output_format>
<success_criteria>...</success_criteria>
<if_uncertain>...</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only" | ... |
(4-8 rows; quote words that literally appear in the prompt)

## Model tuning
- **Claude:** ...
- **GPT:** ... (name the parameter: reasoning.effort, text.verbosity, Structured Outputs, developer message)
- **Gemini:** ... (system instruction placement, data-first, thinking_level, default temperature, response schema)
- **Open-weight:** ... (chat template, explicit steps, numeric limits, example row, sampling)
For image/video/audio cards replace these with the relevant media models and give a COMPLETE model-native prompt for each (e.g. Midjourney with --ar/--stylize parameters; FLUX positive-only paragraph; SDXL prompt + negative_prompt; GPT Image labelled sections; Veo formula with SFX/dialogue lines; Sora with Camera/Mood/Actions/Dialogue and API params for size/seconds).

## Worked example
**Input (filled):** realistic, specific, fictional data (not lorem ipsum).

**Output (abridged):** a realistic, high-quality model output that obeys the prompt's format.

## Pass / fail checks
- **Pass if:** observable checks (2-4 bullets)
- **Fail if:** observable failure signals (2-4 bullets)

## Variations
- 2-3 adaptations, each one or two sentences.

## Safety and limits
One or two sentences (mandatory for health, legal, money, security, children, HR categories; otherwise optional but recommended).

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
