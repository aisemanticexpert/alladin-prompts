---
id: PS-155
title: Create an editorial illustration in a named style family without copying a living artist
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [style decomposition, trait-based style description, style reference from owned images, concept-first composition]
difficulty: Intermediate
best_on: [claude, gpt, gemini, midjourney, flux, stable-diffusion]
modality: image
variables: [ARTICLE_SUMMARY, STYLE_FAMILY, VISUAL_METAPHOR, TARGET_MODELS, PLACEMENT]
keywords: [style family, traits, no artist names, visual metaphor, owned reference, starting value]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-155 · Create an editorial illustration in a named style family without copying a living artist

> **Use it when:** an article needs a conceptual illustration in a recognisable style family (risograph, linocut, mid-century flat, collage) and you want to describe the style by its traits instead of naming any artist.

**Category:** Image and video generation studio · **Technique:** Style decomposition, trait-based description · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); Midjourney, FLUX, SDXL (generation)

## Prerequisites
- A short summary of the article and its main idea.
- A named style family (a movement, technique or print process, not a person).
- An optional visual metaphor, or permission for the model to propose three.
- Placement: aspect ratio and whether a headline will sit on top.
- If you want a style reference image, one you made or licensed.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ARTICLE_SUMMARY}}` | text | yes | 2-4 sentences on what the article argues |
| `{{STYLE_FAMILY}}` | text | yes | For example "two-colour risograph print" |
| `{{VISUAL_METAPHOR}}` | text | no | A chosen metaphor, or "propose three" |
| `{{TARGET_MODELS}}` | list | yes | "Midjourney, FLUX, SDXL" |
| `{{PLACEMENT}}` | text | yes | Aspect ratio and headline space |

## The prompt
```xml
<role>
You are an editorial art director and prompt engineer. You commission conceptual illustrations and describe visual styles precisely by their traits, never by naming individual artists.
</role>

<objective>
Turn the article summary into a visual metaphor and write one model-native prompt per target model that renders it in the named style family. This matters because naming a living artist imitates their personal work without consent and can create legal and reputational risk, while a trait-based description gives a more controllable, original result.
</objective>

<audience>
A magazine designer who will generate options, pick one and place it with a headline.
</audience>

<context>
- Midjourney: prose then parameters (--ar, --stylize, --chaos, --sref, --no, --raw). --sref may point only to an image the team owns or has licensed.
- FLUX: natural-language paragraph, most important content first; describe the positive opposite instead of negatives.
- SDXL: subject, style, context; negative_prompt; weights like (term:1.2); guidance scale.
</context>

<inputs>
<article_summary>{{ARTICLE_SUMMARY}}</article_summary>
<style_family>{{STYLE_FAMILY}}</style_family>
<visual_metaphor>{{VISUAL_METAPHOR}}</visual_metaphor>
<target_models>{{TARGET_MODELS}}</target_models>
<placement>{{PLACEMENT}}</placement>
</inputs>

<method>
1. First decompose the style family into 6 to 8 traits: medium, palette, line, texture, shading, composition habits, typical era.
2. If no metaphor is given, propose three in one line each and pick the clearest.
3. Then write one prompt per target model: metaphor first, then traits, then placement.
4. Finally note one sentence per model on why it differs.
</method>

<constraints>
- Use no artist names, living or dead, and no studio or brand names, because the style must come from traits the team can describe and defend.
- Describe the style family by observable traits, because a trait list reproduces reliably across models and can be edited one trait at a time.
- Use an --sref image only if the brief says it is owned or licensed, because a reference image can copy someone's work as surely as a name.
- Keep the metaphor readable in one glance, because editorial art must work at thumbnail size beside a headline.
- Label numeric parameters as "starting value", because supported values vary by version.
</constraints>

<examples>
Style decomposition example (for "linocut print"): bold carved black lines; visible gouge marks; limited palette of black plus one ink; flat areas with no gradients; slightly uneven ink coverage; strong figure-ground contrast.
</examples>

<output_format>
1. "Style traits" - 6 to 8 bullets.
2. "Metaphor" - the chosen one, plus alternatives if proposed.
3. One section per model: complete prompt in a code block, then "Why it differs:" in one sentence.
4. "Originality check" - 3 bullets.
</output_format>

<success_criteria>
No prompt contains a person's name; the same traits appear in all prompts; each prompt uses only its model's supported syntax.
</success_criteria>

<if_uncertain>
If the style family given is actually a person's name, explain that the card describes styles by traits, ask for the traits the client likes, and offer a style family that shares them.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "style family" | Requests framed as "in the style of [person]" |
| "traits" | Vague style labels that each model interprets differently |
| "no artist names" | Imitation of an individual's personal work |
| "owned or licensed" | Copying through a reference image instead of a name |
| "visual metaphor" | Literal illustrations that repeat the headline |
| "starting value" | Suggested numbers mistaken for documented defaults |

## Model tuning
**Translation step.** Claude: the example decomposition shows the expected depth; keep it in `<examples>`. GPT: modest `reasoning.effort`; ask for the three metaphors only when none is supplied. Gemini: put the no-names rule in the system instruction.

**Generation step.** Filled for a fictional magazine, *Ledger & Lantern*, article "Why small towns are rebuilding their main streets." Style family: two-colour risograph print. Metaphor: a hand watering a row of tiny shopfronts that sprout like seedlings. Placement: 3:2, headline space top left. Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **Midjourney** - metaphor and traits in prose; parameters last.
  ```text
  editorial illustration, a large hand with a watering can tending a row of tiny shopfronts sprouting from soil like seedlings, two-colour risograph print, fluorescent pink and teal inks, visible grain and halftone dots, slight misregistration between colours, flat shapes, bold simple composition, open empty sky in the top left --ar 3:2 --stylize 200 --chaos 10 --no text, letters
  ```
  Why it differs: style strength comes from `--stylize` and variety from `--chaos` (both starting values); add `--sref` only with an image the magazine owns.
- **FLUX** - positive paragraph, metaphor first.
  ```text
  A large hand holding a watering can tends a row of tiny shopfronts that sprout from dark soil like seedlings, each with a small awning and window. Rendered as a two-colour risograph print in fluorescent pink and teal, with visible paper grain, halftone dot shading and a slight misregistration where the two inks overlap. Flat shapes, bold simple composition, plenty of open pale paper in the upper left for a headline. Wide 3:2 format, clean areas free of lettering.
  ```
  Why it differs: FLUX reads a natural paragraph with the subject first and has no negative prompt, so "free of lettering" describes the wanted state.
- **SDXL** - subject, style, context; weights and negatives.
  ```text
  prompt: editorial illustration, hand with watering can tending tiny shopfronts sprouting from soil like seedlings, (two-colour risograph print:1.3), fluorescent pink and teal, halftone dots, paper grain, slight colour misregistration, flat shapes, minimal composition, empty space top left
  negative_prompt: photorealistic, 3d render, gradients, glossy, text, letters, watermark, signature, extra hands, deformed fingers
  settings: width 1216, height 832 (starting value for 3:2), guidance_scale 7 (starting value), steps 30 (starting value), record the seed
  ```
  Why it differs: SDXL needs the style weighted to beat its photographic default, and unwanted looks go in `negative_prompt`.

## Worked example
**Input (filled):** Summary: "Across three regions, councils are funding small grants for empty shopfronts; the article follows two towns where locals opened bakeries and repair shops." Style family: two-colour risograph print. Metaphor: propose three. Models: Midjourney, FLUX, SDXL. Placement: 3:2, headline top left.

**Output (abridged):**
Style traits: two inks (fluorescent pink, teal); halftone dot shading; visible paper grain; slight misregistration; flat shapes; no gradients; bold silhouettes.
Metaphor: 1) hand watering shopfront seedlings (chosen: reads at a glance); 2) a key unlocking a high street; 3) a quilt of shop windows being stitched.
Midjourney / FLUX / SDXL: [prompts as above].
Originality check: no names in any prompt; no --sref used; compare outputs against the magazine's previous covers for unintended repetition.

## Pass / fail checks
- **Pass if:** no prompt contains a person's or studio's name.
- **Pass if:** all three prompts list the same core traits.
- **Fail if:** the style is described only by a vague label ("retro") with no traits.
- **Fail if:** an --sref image of unknown ownership is suggested.

## Variations
- **House style:** build a trait list from your own past covers and reuse it as a fixed style block.
- **Black-and-white edition:** change only the palette trait to "black ink on cream paper" and keep the rest.

## Safety and limits
Describe styles by traits and use only owned or licensed reference images; if a client asks for a living artist's style, commission that artist or a human illustrator instead.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
