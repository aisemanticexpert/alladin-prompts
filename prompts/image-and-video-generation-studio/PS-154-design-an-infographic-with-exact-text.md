---
id: PS-154
title: Design an infographic with exact text
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [text manifest, quoted exact text, layout zones, proofreading pass]
difficulty: Advanced
best_on: [claude, gpt, gemini, gpt-image, gemini-image]
modality: image
variables: [INFOGRAPHIC_BRIEF, TEXT_MANIFEST, DATA_POINTS, TARGET_MODELS, CANVAS]
keywords: [verbatim, text manifest, in quotes, every string, proofread, typeset afterwards]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-154 · Design an infographic with exact text

> **Use it when:** you need a one-page infographic where every heading, label and number must be spelled and stated exactly, and you want prompts for the image models that handle text best.

**Category:** Image and video generation studio · **Technique:** Text manifest, quoted exact text, layout zones · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (translation step); GPT Image, Gemini image (generation)

## Prerequisites
- The finished copy: title, section headings, labels, numbers, footnote. Text must be final before generation.
- The data points, already checked against their source.
- Canvas size and orientation, and where it will be shown.
- A plan to proofread every rendered word and number, and a fallback (layout software) for any string the model gets wrong.

## Why diffusion-style models struggle with text
Diffusion-style generators build an image by gradually refining noise toward something that matches the prompt as a whole. In general, they learn letters as visual shapes that look right in context, not as a sequence of characters to spell, so long strings often come out with plausible-looking but wrong letters, and small labels suffer most. That is why this card targets GPT Image and Gemini image, whose prompting guides support quoted exact text, and why it still asks for a proofreading pass. For Midjourney, FLUX or SDXL, generate the illustration with blank panels and typeset the text afterwards.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{INFOGRAPHIC_BRIEF}}` | text | yes | Topic, audience, tone, visual style |
| `{{TEXT_MANIFEST}}` | list | yes | Every string that must appear, in reading order |
| `{{DATA_POINTS}}` | list | yes | Numbers with labels and units, already verified |
| `{{TARGET_MODELS}}` | list | yes | "GPT Image, Gemini image" |
| `{{CANVAS}}` | text | yes | For example "portrait 2:3, A4 poster" |

## The prompt
```xml
<role>
You are an information designer and prompt engineer. You lay out infographics so that text is legible, short and exact, and you write prompts for image models that render quoted text.
</role>

<objective>
Turn the brief, text manifest and data into a layout plan and one complete, model-native prompt per target model in which every string appears verbatim. This matters because a single wrong digit or misspelled heading makes an infographic misleading and unusable.
</objective>

<audience>
A communications officer who will generate the image, proofread it against the manifest, and fix any wrong string in layout software.
</audience>

<context>
- GPT Image: labelled sections (Scene, Subject, Details, Constraints); every string in quotes with placement and typography.
- Gemini image: describe style, subject and composition; quote each string and name the font style.
- Both models render text far better when strings are short, few and placed in clearly described zones.
</context>

<inputs>
<infographic_brief>{{INFOGRAPHIC_BRIEF}}</infographic_brief>
<text_manifest>{{TEXT_MANIFEST}}</text_manifest>
<data_points>{{DATA_POINTS}}</data_points>
<target_models>{{TARGET_MODELS}}</target_models>
<canvas>{{CANVAS}}</canvas>
</inputs>

<method>
1. First check the manifest: flag any string over 8 words and any number missing a unit.
2. Divide the canvas into named zones (header, three panels, footer) and assign each string to one zone.
3. Then write one prompt per target model, quoting every string exactly once in its zone.
4. Finally produce a proofreading checklist that lists every string in reading order.
</method>

<constraints>
- Reproduce every string verbatim, in quotes, because paraphrase changes meaning and numbers.
- Add no words, numbers or icons with labels beyond the manifest, because unrequested text cannot be checked against a source.
- Keep each string to 8 words or fewer where the manifest allows, and suggest a shorter version where it does not, because short strings render more reliably.
- Specify font style, weight and size relationship (title largest), because typography carries the hierarchy.
- Use simple flat icons without embedded lettering, because icons with text add unverified strings.
</constraints>

<output_format>
1. "Manifest check" - flagged strings with a suggested shorter version.
2. "Layout zones" - a table: Zone | Strings | Visual.
3. One section per model: the complete prompt in a code block, then "Why it differs:" in one sentence.
4. "Proofreading checklist" - every string as a checkbox line in reading order.
</output_format>

<success_criteria>
Every manifest string appears once in each prompt, character for character; no prompt introduces new text; the checklist matches the manifest exactly.
</success_criteria>

<if_uncertain>
If the manifest has more than about 25 strings, recommend generating the illustration with empty labelled zones and typesetting the text in layout software, and still provide the prompts for a short version.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" / "in quotes" | Reworded headings and altered numbers |
| "every string" | Labels silently dropped from the layout |
| "Add no words, numbers" | Invented captions and fake data |
| "8 words or fewer" | Long strings that render with errors |
| "zones" | Text floating anywhere and overlapping graphics |
| "Proofreading checklist" | Publishing without comparing against the source copy |

## Model tuning
**Translation step.** Claude: put the manifest and data in their tags above the method; ask it to check the manifest first, as written. GPT: use Structured Outputs to return the zone table as JSON if a script builds the layout. Gemini: give one filled example of a quoted zone line so the format is repeated identically.

**Generation step.** Filled for a fictional water utility, **Brookmere Water**, poster "Three ways to save water at home", portrait 2:3. Check the current model version's supported sizes and set them in the API or app, not in prose.

- **GPT Image** - labelled sections; every string quoted with placement.
  ```text
  Scene: A clean, friendly public-information poster, portrait 2:3, white background with soft blue accents.
  Subject: An infographic with a header, three stacked panels and a footer.
  Details:
  - Header, top centre, bold rounded sans-serif, largest text: "Three ways to save water at home"
  - Panel 1, left icon of a shower head, text to the right in medium weight: "Shorter showers" and below it, smaller: "Aim for a 4-minute shower"
  - Panel 2, icon of a dripping tap: "Fix dripping taps" and below it: "Check washers every year"
  - Panel 3, icon of a full washing machine: "Full loads only" and below it: "Run the machine when it is full"
  - Footer, bottom centre, small regular weight: "Brookmere Water - brookmere.example"
  Flat icons in two blues, no lettering inside icons. Generous margins, clear hierarchy.
  Constraints: Render each quoted string exactly as written, once, in its stated place. No other text, numbers or labels anywhere in the image.
  ```
  Why it differs: GPT Image follows a Constraints section and per-string placement, which is what keeps the text exact.
- **Gemini image** - natural description, quoted strings, named font.
  ```text
  A clean, friendly public-information poster in portrait format, white background with soft blue accents and flat two-tone blue icons. At the top, in a bold rounded sans-serif font, the title "Three ways to save water at home". Below it, three stacked panels, each with an icon on the left and text on the right in the same font. First panel, a shower head icon, heading "Shorter showers", and under it in smaller text "Aim for a 4-minute shower". Second panel, a dripping tap icon, heading "Fix dripping taps", and under it "Check washers every year". Third panel, a washing machine icon, heading "Full loads only", and under it "Run the machine when it is full". At the bottom, in small text, "Brookmere Water - brookmere.example". The icons contain no letters, and there is no other text on the poster.
  ```
  Why it differs: Gemini image reads one flowing description with a named font; fix any wrong string in a follow-up turn ("change the second panel's small text to ...").

## Worked example
**Input (filled):** Brief: "Household water-saving poster for libraries and the utility website; friendly, plain English." Manifest: the eight strings above. Data: "4-minute shower" target (Brookmere's own campaign target, approved by its comms team). Models: GPT Image, Gemini image. Canvas: portrait 2:3.

**Output (abridged):**
Manifest check: all strings 8 words or fewer except "Run the machine when it is full" (7 words, accepted). All numbers have units.
Layout zones:
| Zone | Strings | Visual |
|---|---|---|
| Header | "Three ways to save water at home" | none |
| Panel 1 | "Shorter showers"; "Aim for a 4-minute shower" | shower icon |
| Footer | "Brookmere Water - brookmere.example" | none |
Proofreading checklist: [ ] "Three ways to save water at home" [ ] "Shorter showers" ... (8 lines)

## Pass / fail checks
- **Pass if:** each prompt quotes all eight strings, character for character.
- **Pass if:** the proofreading checklist matches the manifest in order and count.
- **Fail if:** a prompt adds a tagline, statistic or label not in the manifest.
- **Fail if:** the rendered image is published without a string-by-string check.

## Variations
- **Bilingual:** add a second manifest column and a zone for each language; proofread each with a fluent reader.
- **Diffusion fallback:** for Midjourney, FLUX or SDXL, ask for the same layout with empty panels and typeset all text afterwards.

## Safety and limits
Public-information graphics must be accurate: verify every number against its source before generation and again in the final image, and correct errors in layout software rather than trusting a regenerated image.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
