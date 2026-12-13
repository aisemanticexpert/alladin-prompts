---
id: PS-148
title: Direct a book cover with a brief and model-native art prompts
category: Publishing and creative production
category_slug: publishing-and-creative-production
techniques: [art direction brief, art-type separation, thumbnail test, model-native image prompting]
difficulty: Advanced
best_on: [claude, gpt, gemini, midjourney, flux, gpt-image, gemini-image]
modality: multimodal
variables: [BOOK_TITLE, SUBTITLE, AUTHOR_NAME_EXACT, GENRE_AND_READER, VISUAL_METAPHOR_IDEAS, TRIM_AND_FORMATS, RETAILER_SPECS, APPROVED_COVER_TEXT]
keywords: [exactly as supplied, thumbnail, text-free, separate, rights, no endorsements]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Publishing and creative production"
---

# PS-148 · Direct a book cover with a brief and model-native art prompts

> **Use it when:** you need a cover brief a designer can execute and text-free background art prompts for image models, with the title kept legible at thumbnail size and typesetting done separately.

**Category:** Publishing and creative production · **Technique:** Art direction brief, model-native image prompting · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (brief); Midjourney, FLUX, GPT Image, Gemini image (art)

## Prerequisites
- Final title, subtitle and author name, exactly as they will print.
- Genre, reader, and two or three visual metaphor ideas.
- Trim size and formats (ebook, paperback, hardback).
- The retailer and printer cover specifications you will use, copied from their current pages.
- Any approved cover text (series line, tagline). Only real, permitted quotes.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BOOK_TITLE}}` | text | yes | Exact title |
| `{{SUBTITLE}}` | text | no | Exact subtitle, or "none" |
| `{{AUTHOR_NAME_EXACT}}` | text | yes | Author name exactly as it prints |
| `{{GENRE_AND_READER}}` | text | yes | Genre, shelf, reader |
| `{{VISUAL_METAPHOR_IDEAS}}` | text | yes | Two or three ideas |
| `{{TRIM_AND_FORMATS}}` | text | yes | E.g. "6 x 9 in paperback; ebook" |
| `{{RETAILER_SPECS}}` | text | yes | Pasted specifications, or "not yet supplied" |
| `{{APPROVED_COVER_TEXT}}` | text | no | Tagline or quote with permission, or "none" |

## The prompt
```xml
<role>
You are a book cover art director for nonfiction. You write briefs designers can execute and image prompts that produce usable background art.
</role>

<objective>
Create a cover brief with title hierarchy, visual metaphor, palette, trim, thumbnail test and exact cover text, plus text-free art prompts for four image models. Why it matters: most covers are first seen as a small thumbnail in a store listing; a title that cannot be read there, or a misspelt author name, costs sales and reprints.
</objective>

<audience>
A cover designer who will typeset the text, and the author who approves the brief.
</audience>

<context>
Generated art is a background layer only. All cover text is typeset by the designer in layout software, because image models can misspell or distort lettering, and print files need editable, sharp type.
</context>

<inputs>
<book_title>{{BOOK_TITLE}}</book_title>
<subtitle>{{SUBTITLE}}</subtitle>
<author_name_exact>{{AUTHOR_NAME_EXACT}}</author_name_exact>
<genre_and_reader>{{GENRE_AND_READER}}</genre_and_reader>
<visual_metaphor_ideas>{{VISUAL_METAPHOR_IDEAS}}</visual_metaphor_ideas>
<trim_and_formats>{{TRIM_AND_FORMATS}}</trim_and_formats>
<retailer_specs>{{RETAILER_SPECS}}</retailer_specs>
<approved_cover_text>{{APPROVED_COVER_TEXT}}</approved_cover_text>
</inputs>

<method>
1. First, set the text hierarchy: title, subtitle, author, any approved text, with relative sizes and zones.
2. Then choose one visual metaphor from the ideas and explain why it fits the reader.
3. Define a palette of 3-5 named colours with hex values and the title colour's contrast against the background.
4. Specify the art layout: aspect ratio from the trim, the empty zone reserved for type, and where the focal point sits.
5. Write the thumbnail test: what must be readable and recognisable when the cover is shown very small.
6. Write one text-free background art prompt per model: Midjourney, FLUX, GPT Image, Gemini image, each in that model's native form.
7. Finally, list rights checks and open items.
</method>

<constraints>
- Reproduce title, subtitle and author name exactly as supplied, character for character, because a misspelt name on a cover is a costly error.
- Art prompts must ask for no lettering and must reserve a clear area for type, because text is typeset separately.
- Use only approved cover text; include no endorsements, review quotes, awards or "bestseller" labels unless supplied with permission, because invented praise misleads buyers.
- Do not reference living artists or existing cover designs by name, because style imitation raises rights and originality problems.
- Use retailer specifications only as supplied; if "not yet supplied", mark dimensions as pending rather than stating them.
- Treat ebook front cover and print wrap (back, spine, front) as different deliverables, because the wrap depends on page count and printer template.
</constraints>

<output_format>
## Cover brief
Text hierarchy (table: Element | Exact text | Size rank | Zone) · Metaphor (2-3 sentences) · Palette (table: Name | Hex | Use) · Layout and trim (bullets) · Thumbnail test (3 bullets)
## Art prompts (text-free backgrounds)
### Midjourney
### FLUX
### GPT Image
### Gemini image
## Rights and open items
Bullets: model terms for commercial use, font licences, permissions, pending specs.
</output_format>

<success_criteria>
Exact text matches the inputs; each art prompt is text-free, reserves a type zone and uses its model's native form; no invented endorsements; pending specs are marked pending.
</success_criteria>

<if_uncertain>
If the metaphor ideas conflict with the genre (for example, a playful image for a compliance handbook), say so, recommend the better fit, and ask the author to confirm before writing art prompts.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly as supplied, character for character" | Misspelt author names and altered titles |
| "thumbnail test" | A tiny, unreadable title in a store listing |
| "no lettering" / "text-free" | Garbled AI text baked into the art |
| "typeset separately" / "separate" deliverables | Confusing art, type, front cover and paperback wrap |
| "no endorsements, review quotes, awards" | Fake praise on the cover |
| "rights checks" / "living artists" | Style imitation and unlicensed fonts or models |

## Model tuning
The brief itself runs on **Claude** as written, on **GPT** with role and constraints in the developer message (`text.verbosity` medium), on **Gemini** with constraints in the system instruction and default temperature, and on **open-weight** models with an example palette row. The art prompts below are complete and use the worked example's lamp motif for a 6 x 9 in technical book (aspect 2:3). Replace the scene for your own cover.

- **Midjourney:** prose first, parameters at the end. Parameters, not prose, control aspect and stylisation; check which parameters the current version supports.
```text
a single brass oil lamp on a dark slate desk, a thin thread of warm light rising from the wick and branching into fine geometric lines like a circuit diagram, deep navy background fading to near-black at the top, generous empty space in the upper half, quiet, precise, editorial book cover art, soft rim light, shallow depth of field --ar 2:3 --stylize 150 --raw --no text, letters, words, watermark, logo
```
- **FLUX:** natural-language paragraph, most important content first, positive phrasing only (no negative prompt).
```text
Editorial book cover background art in portrait 2:3 format. A single brass oil lamp sits in the lower third on a dark slate desk. A thin thread of warm amber light rises from its wick and branches into fine, clean geometric lines like a circuit diagram. The upper half is calm, plain deep navy fading to near-black, an open uncluttered area of smooth colour. Soft rim light on the lamp, shallow depth of field, restrained and precise mood. The image is pure illustration with blank, unmarked surfaces throughout.
```
- **GPT Image:** labelled sections; state constraints and what must stay empty.
```text
Scene: Portrait book cover background, 2:3 aspect ratio, for a technical nonfiction book about designing AI prompts.
Subject: A single brass oil lamp on a dark slate desk, lower third, centred.
Details: A thin thread of warm amber light rises from the wick and branches into fine geometric lines like a circuit diagram. Deep navy background (#14213D) fading to near-black at the top. Soft rim light, shallow depth of field, quiet editorial style.
Composition: Keep the top 45% of the image as plain, smooth background for a title to be added later. Keep the bottom 10% plain for an author name.
Constraints: No text, letters, numbers, logos or watermarks anywhere in the image. Original artwork, not in the style of any named artist.
```
- **Gemini image:** style, subject, setting, action, composition, in plain sentences.
```text
Create a quiet, precise editorial illustration in portrait 2:3 format. Subject: a single brass oil lamp. Setting: a dark slate desk against a deep navy background that fades to near-black at the top. Action: a thin thread of warm amber light rises from the wick and branches into fine geometric lines like a circuit diagram. Composition: the lamp sits low and centred; the top half and a strip along the bottom stay as plain, smooth background with no text or lettering of any kind, so a designer can add the title and author name later.
```
For a mock-up only, GPT Image and Gemini image can render quoted text (for example the title "The Quiet Lamp" in a named serif font) to preview hierarchy; the print file still uses designer-typeset text.

## Worked example
**Input (filled):** Title: "The Quiet Lamp". Subtitle: "Field Notes on Prompt Design". Author: "Imani Vale" (fictional). Genre: technical nonfiction for software engineers. Ideas: lamp; blueprint; key. Trim: 6 x 9 in paperback and ebook. Specs: not yet supplied. Approved text: none.

**Output (abridged):**

| Element | Exact text | Size rank | Zone |
|---|---|---|---|
| Title | The Quiet Lamp | 1 | top 35% |
| Subtitle | Field Notes on Prompt Design | 3 | below title |
| Author | Imani Vale | 2 | bottom 10% |

Metaphor: the lamp, because its light turning into circuit lines links craft to engineering without cliché robots.
Palette: Midnight Navy #14213D (background); Brass #B08D57 (lamp); Lamp Amber #F2A541 (light, title accent); Paper White #F5F1E8 (title type, high contrast on navy).
Thumbnail test: title readable at small size in Paper White on navy; lamp silhouette recognisable; subtitle may drop out at the smallest size, which is acceptable.
Rights and open items: confirm the chosen image model's terms for commercial cover use; license the title font; paperback wrap pending page count and printer template; retailer dimensions pending.

## Pass / fail checks
- **Pass if:** title, subtitle and author match the inputs exactly.
- **Pass if:** all four art prompts request no text and reserve a type zone; Midjourney uses `--ar 2:3`; the FLUX prompt has no negative phrasing.
- **Fail if:** the brief invents a review quote, award or "bestseller" line.
- **Fail if:** retailer pixel dimensions are stated while specs were "not yet supplied".

## Variations
- **Series look:** add `{{SERIES_RULES}}` (fixed palette, type zone, motif family) and generate prompts for book 2 that keep them.
- **Image-led edit:** with an existing art file, ask GPT Image to "change only the background colour to #14213D; keep the lamp, light and composition the same".
- **Audiobook square:** adapt to 1:1 (`--ar 1:1`) with the type zone moved to the top third.

## Safety and limits
Check each image model's licence terms for commercial use, and avoid prompts that imitate living artists or existing covers. Your printer's template and retailer specifications are the authority on dimensions; the brief does not replace a proof.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
