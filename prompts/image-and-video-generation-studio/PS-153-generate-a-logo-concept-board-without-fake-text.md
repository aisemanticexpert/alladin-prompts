---
id: PS-153
title: Generate a logo concept board without fake text
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [symbol-text separation, quoted exact text, positive phrasing, concept board grid]
difficulty: Intermediate
best_on: [claude, gpt, gemini, gpt-image, gemini-image, midjourney, flux]
modality: image
variables: [BRAND_BRIEF, BRAND_NAME, CONCEPT_DIRECTIONS, TARGET_MODELS, COLOUR_PALETTE]
keywords: [symbol only, exact text in quotes, no lettering, blank space, concept, final artwork is redrawn]
completeness_score: 21
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-153 · Generate a logo concept board without fake text

> **Use it when:** you want quick visual logo directions from image models without getting boards full of misspelled pseudo-letters, and you need each model briefed to its strength.

**Category:** Image and video generation studio · **Technique:** Symbol-text separation, quoted exact text · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); GPT Image, Gemini image, Midjourney, FLUX (generation)

## Prerequisites
- A brand brief: what the business does, audience, three personality words, places the logo will appear.
- The exact brand name, spelled as it must appear.
- Two to four concept directions (for example "leaf + drop", "monogram", "abstract wave").
- A colour palette, ideally with hex values.
- A plan to have a designer redraw the chosen concept as vector artwork; generated images are concepts, not final logos.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BRAND_BRIEF}}` | text | yes | Business, audience, personality, uses |
| `{{BRAND_NAME}}` | text | yes | Exact spelling, including capitals |
| `{{CONCEPT_DIRECTIONS}}` | list | yes | Two to four directions to explore |
| `{{TARGET_MODELS}}` | list | yes | For example "GPT Image, Gemini image, Midjourney, FLUX" |
| `{{COLOUR_PALETTE}}` | list | yes | Named colours or hex values |

## The prompt
```xml
<role>
You are a brand identity designer and prompt engineer. You use image models for early logo concepts and you know which models render text reliably and which do not.
</role>

<objective>
Write model-native prompts for a logo concept board: symbol-only prompts for models that tend to produce fake letters, and symbol-plus-wordmark prompts, with the exact text in quotes, for models that render text well. This matters because a board full of garbled letters wastes the client review and can make a good symbol look amateur.
</objective>

<audience>
A small-business owner and their designer, who will choose one or two directions to refine into vector artwork.
</audience>

<context>
- Midjourney and FLUX are diffusion-style generators whose letterforms are often unreliable; brief them for symbol only and leave clean blank space where a wordmark will later be typeset.
- FLUX has no negative prompt: describe the positive state ("plain, empty background with nothing written on it").
- Midjourney accepts --no and parameters at the end.
- GPT Image: put exact text in quotes and state placement and typography; labelled sections.
- Gemini image: quote the text and name a font style.
</context>

<inputs>
<brand_brief>{{BRAND_BRIEF}}</brand_brief>
<brand_name>{{BRAND_NAME}}</brand_name>
<concept_directions>{{CONCEPT_DIRECTIONS}}</concept_directions>
<target_models>{{TARGET_MODELS}}</target_models>
<colour_palette>{{COLOUR_PALETTE}}</colour_palette>
</inputs>

<method>
1. First translate each concept direction into a concrete symbol description: shapes, line weight, fill, negative space.
2. Decide per model: symbol only (Midjourney, FLUX) or symbol plus wordmark (GPT Image, Gemini image).
3. Then write one prompt per model that shows all directions as a grid on a single board.
4. Finally list what a reviewer checks before showing the board.
</method>

<constraints>
- Spell the brand name exactly as given and only in models that render text well, because a misspelled name on a concept board is the first thing a client sees.
- Ask diffusion-style models for symbol only with blank space, because fake letters are harder to ignore than empty space.
- Keep marks flat, simple and legible at small size, because logos must work as a favicon and on a stamp.
- Use only the supplied colours, because the palette has already been agreed.
- Avoid resemblance to known brand marks, because the concept must be original and registrable.
- Label numeric parameters as "starting value", because supported values vary by version.
</constraints>

<output_format>
1. "Symbol descriptions" - one line per direction.
2. One section per model: the complete prompt in a code block, then "Why it differs:" in one sentence.
3. "Before you show the board" - 4 bullets, including "final artwork is redrawn as vector by a designer".
</output_format>

<success_criteria>
No symbol-only prompt asks for letters; every text-capable prompt quotes the exact brand name once; palette and directions match across models.
</success_criteria>

<if_uncertain>
If a concept direction depends on letters (a monogram), give it only to the text-capable models and say so; for diffusion-style models substitute an abstract version of the same idea.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "symbol only" | Pseudo-letters invented by models that render text poorly |
| "exact text in quotes" | Misspelled or reworded brand names |
| "blank space" | A layout with nowhere to typeset the real wordmark |
| "positive state" | FLUX drawing text because "text" was named |
| "flat, simple and legible at small size" | Detailed illustrations that fail as a favicon |
| "final artwork is redrawn as vector" | Treating a raster concept as a finished logo |

## Model tuning
**Translation step.** Claude: keep the per-model decision in step 2 explicit; it follows it literally. GPT: low `text.verbosity` keeps the board notes short. Gemini: include the context rules in the system instruction and give one filled example section so formats match.

**Generation step.** Filled for a fictional refill shop, **Tidewell Refills** (bulk soap and cleaning products). Directions: wave inside a drop; circular refill arrow; leaf and bottle. Palette: deep teal #1F5F5B, sea-glass green #A8D5BA, off-white #F7F4EC. Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **GPT Image** - labelled sections, quoted name.
  ```text
  Scene: A clean logo concept board on an off-white (#F7F4EC) background, three concepts in a row, evenly spaced.
  Subject: Three flat vector-style logo concepts for a refill shop. 1) A single water drop containing a gentle wave. 2) A circular arrow forming a loop around a small drop. 3) A leaf whose stem curves into a simple bottle outline.
  Details: Under each symbol, the wordmark "Tidewell Refills" set in a rounded geometric sans-serif, medium weight, centred, in deep teal #1F5F5B. Symbols in deep teal and sea-glass green #A8D5BA only. Flat fills, no gradients, generous margins.
  Constraints: Spell the text exactly "Tidewell Refills" under each concept and nowhere else. No other words, numbers or taglines.
  ```
  Why it differs: GPT Image renders quoted text with stated placement and typography, so it can show the full lockup.
- **Gemini image** - quoted text and named font style.
  ```text
  A minimalist logo concept board on an off-white background showing three flat logo ideas side by side for a refill shop: a water drop containing a gentle wave, a circular refill arrow looping around a small drop, and a leaf whose stem becomes a simple bottle outline. Each symbol uses only deep teal and sea-glass green. Beneath each symbol, write "Tidewell Refills" in a clean rounded sans-serif font, centred, in deep teal. Plenty of white space around each concept.
  ```
  Why it differs: Gemini image takes a natural description with the quoted text and a named font; ask for corrections in follow-up turns ("make the arrow thicker").
- **Midjourney** - symbol only, blank space, `--no` for letters.
  ```text
  logo concept board, three flat minimalist vector symbols in a row on an off-white background: a water drop containing a gentle wave, a circular arrow looping around a small drop, a leaf whose stem curves into a bottle outline, deep teal and sea-glass green only, bold simple shapes, even line weight, generous empty space beneath each symbol --ar 3:2 --stylize 50 --no text, letters, words, typography, watermark
  ```
  Why it differs: Midjourney reads `--no` for exclusions; a low `--stylize` (starting value) keeps marks simple rather than ornamental.
- **FLUX** - symbol only, positive description of empty areas.
  ```text
  A logo concept board on a plain off-white background with three flat minimalist symbols arranged in a single row. On the left, a water drop that contains a gentle wave. In the centre, a circular arrow that loops around a small drop. On the right, a leaf whose stem curves into a simple bottle outline. Each symbol uses only deep teal and sea-glass green with bold, even line weight and flat fills. Beneath each symbol is a clean, empty band of off-white with nothing written on it. Crisp vector-style edges, wide 3:2 layout.
  ```
  Why it differs: FLUX has no negative prompt, so the blank band is described positively ("nothing written on it") instead of naming text.

## Worked example
**Input (filled):** Brief: "Tidewell Refills, a neighbourhood refill shop for soap and cleaners. Calm, honest, coastal. Used on bottles, a shop sign, Instagram avatar." Name: Tidewell Refills. Directions: wave-in-drop, refill loop, leaf-bottle. Models: GPT Image, Gemini image, Midjourney, FLUX. Palette: #1F5F5B, #A8D5BA, #F7F4EC.

**Output (abridged):**
Symbol descriptions: 1) single drop, interior wave in negative space; 2) thick circular arrow, small drop at centre; 3) leaf with stem becoming a bottle outline.
GPT Image: [prompt as above]. Why it differs: renders the quoted wordmark.
Midjourney: [prompt as above]. Why it differs: symbol only; letters excluded with `--no`.
Before you show the board: check spelling on every text render; view each symbol at 32 px; search for look-alike marks; plan a vector redraw.

## Pass / fail checks
- **Pass if:** Midjourney and FLUX prompts never ask for the brand name.
- **Pass if:** GPT Image and Gemini image prompts quote "Tidewell Refills" exactly.
- **Fail if:** a board shows garbled letters and the prompt did not request blank space.
- **Fail if:** colours outside the palette appear in the prompts.

## Variations
- **Monogram round:** run only the text-capable models with a quoted "TR" monogram and a named letter style.
- **Mono test:** add a one-colour version of each symbol in deep teal to check it works without colour.

## Safety and limits
Generated marks may unintentionally resemble existing trademarks; run a trademark search and have a designer produce original vector artwork before registering or using a logo.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 21/24*
