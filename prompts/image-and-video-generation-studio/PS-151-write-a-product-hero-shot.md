---
id: PS-151
title: Write a product hero shot for five image models
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [brief-to-prompt translation, model-native packaging, positive phrasing, parameters over prose]
difficulty: Intermediate
best_on: [claude, gpt, gemini, midjourney, flux, stable-diffusion, gpt-image, gemini-image]
modality: image
variables: [CREATIVE_BRIEF, PRODUCT_FACTS, TARGET_MODELS, ASPECT_RATIO, MUST_NOT_CHANGE]
keywords: [model-native, most important content first, positive opposite, parameters, starting value, exactly as described]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-151 · Write a product hero shot for five image models

> **Use it when:** you have one creative brief for a product hero image and need a ready-to-paste prompt for each image model your team uses, instead of pasting the same sentence everywhere.

**Category:** Image and video generation studio · **Technique:** Brief-to-prompt translation, model-native packaging · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); Midjourney, FLUX, SDXL, GPT Image, Gemini image (generation)

## Prerequisites
- A written creative brief: product, mood, setting, light, camera angle, where the image will be used.
- Product facts that must be rendered correctly: colour names, material, finish, shape, any label wording.
- The list of image models you will actually run, and the aspect ratio of the placement (web banner, product page, social post).
- Access to each model's current documentation, because supported parameters change between versions.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CREATIVE_BRIEF}}` | text | yes | The brief as the client or art director wrote it |
| `{{PRODUCT_FACTS}}` | list | yes | Colour, material, finish, shape, label text |
| `{{TARGET_MODELS}}` | list | yes | For example "Midjourney, FLUX, SDXL, GPT Image, Gemini image" |
| `{{ASPECT_RATIO}}` | text | yes | For example "16:9" or "4:5" |
| `{{MUST_NOT_CHANGE}}` | list | no | Product details that must match the real item, or "none" |

## The prompt
```xml
<role>
You are a senior art director and prompt engineer who writes production prompts for commercial product photography across several image models. You know that each model reads a prompt differently and you package one brief in each model's native form.
</role>

<objective>
Turn the creative brief into one complete, model-native prompt per target model for a product hero shot. This matters because a sentence that works in one model fails in another: one model ignores negative wording, another needs parameters at the end, another reads labelled sections. Model-native prompts give the team comparable first drafts and save rounds of rework.
</objective>

<audience>
A designer who will paste each prompt into the named tool, compare results side by side and choose one. They know the tools but not the prompting differences.
</audience>

<context>
Model rules to apply:
- Midjourney: descriptive prose first, parameters at the end (--ar, --stylize, --chaos, --no, --raw, --sref). Parameters, not prose, control aspect and stylisation.
- FLUX: natural-language paragraph, most important content first; no negative prompt, so describe the positive opposite.
- SDXL: subject, style, context; separate negative_prompt; optional weights such as (term:1.2); guidance scale, steps, seed, size as settings.
- GPT Image: labelled sections Scene, Subject, Details, Constraints; any visible text in quotes with placement and typography.
- Gemini image: style, subject, setting, action, composition, in plain sentences; quoted text with a named font.
</context>

<inputs>
<creative_brief>{{CREATIVE_BRIEF}}</creative_brief>
<product_facts>{{PRODUCT_FACTS}}</product_facts>
<target_models>{{TARGET_MODELS}}</target_models>
<aspect_ratio>{{ASPECT_RATIO}}</aspect_ratio>
<must_not_change>{{MUST_NOT_CHANGE}}</must_not_change>
</inputs>

<method>
1. First extract a shot list from the brief: subject, surface, background, light direction and quality, lens and angle, mood, colour palette, placement.
2. Mark which product facts must appear exactly as described.
3. Then write one prompt per target model, following that model's rules in the context.
4. Finally write one line per model on why that prompt differs and which parameters matter.
</method>

<constraints>
- Keep the product facts identical across all prompts, because the comparison is only fair if every model is asked for the same product.
- Put the most important content first in every prompt, because FLUX guidance asks for it and it keeps the product the clear subject in every model.
- For models without negative prompts, describe the positive opposite ("clean seamless backdrop", not "no clutter"), because negatives can introduce the very object named.
- Put aspect ratio, stylisation and seeds in parameters or settings, not prose, because these models read parameters for those controls.
- Label any numeric parameter you choose as "starting value", because good values depend on the model version and the image.
- Add no logos, brand names or text the brief did not supply, because invented marks create legal and accuracy problems.
</constraints>

<output_format>
1. "Shot list" - 6 to 8 bullets.
2. One section per target model, in the order given: a heading with the model name, the complete prompt in a code block, then "Why it differs:" in one sentence.
3. "Check before running" - 3 bullets, including "Confirm the current version supports each parameter used."
</output_format>

<success_criteria>
Each prompt can be pasted unchanged into its tool; product facts match across all prompts; every numeric value is labelled as a starting value; no model receives syntax it does not support.
</success_criteria>

<if_uncertain>
If the brief leaves out light, angle or background, choose a conventional studio default, state it in the shot list as "assumed", and keep it identical across models. If a target model is not covered by the context rules, write a plain descriptive paragraph and say so.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "model-native" | One generic sentence pasted into every tool |
| "most important content first" | The product being treated as a background detail |
| "positive opposite" | FLUX drawing the clutter it was told to avoid |
| "parameters, not prose" | "Wide format" in words while the image comes out square |
| "starting value" | Readers treating a suggested number as a documented default |
| "exactly as described" | Colour or finish drifting between models |

## Model tuning
**Translation step.** Claude: keep the XML tags and the context block at the top; ask it to plan the shot list first, as the method does. GPT: place role, context and constraints in the developer message and the brief in the user message; a moderate `reasoning.effort` is enough. Gemini: keep the system instruction with the model rules and put the brief last; leave temperature at the default.

**Generation step.** The prompts below are filled for a fictional brand: the Corvel "Ridge" insulated bottle, matte sage green, brushed steel cap, on wet slate at dawn, 16:9 web banner. Values marked "starting value" are suggestions to tune; check the current model version's supported parameters before running.

- **Midjourney** - prose then parameters; aspect and stylisation live in parameters.
  ```text
  product hero photograph of a matte sage-green insulated steel bottle with a brushed steel cap, standing upright on a wet dark slate slab, soft dawn light from the left, fine water droplets on the bottle, shallow depth of field, misty pine forest softly blurred behind, cool green and grey palette, commercial studio quality --ar 16:9 --stylize 100 --raw --no text, logo
  ```
  Why it differs: `--ar 16:9` sets the banner shape and `--raw` with a low `--stylize` (starting value) keeps the product realistic rather than painterly.
- **FLUX** - one positive paragraph, product first.
  ```text
  A matte sage-green insulated steel bottle with a brushed steel cap stands upright in the centre-left of the frame on a wet, dark slate slab. Soft dawn light comes from the left and catches fine water droplets on the bottle's surface. Behind it, a misty pine forest falls away into a smooth, soft blur. The surface of the bottle is plain and clean, without any printing. Cool palette of sage green, slate grey and pale morning blue. Shot like a premium commercial product photograph with a 100mm lens at eye level, shallow depth of field, wide 16:9 composition with open space on the right for a headline.
  ```
  Why it differs: no negative prompt exists, so "plain and clean, without any printing" is stated as a positive description, and the product leads the paragraph.
- **SDXL** - comma-led subject, style, context; separate negatives; settings outside the prompt.
  ```text
  prompt: (matte sage green insulated steel bottle:1.2), brushed steel cap, standing on wet dark slate, water droplets, soft dawn light from left, misty pine forest background, shallow depth of field, commercial product photography, 100mm lens, high detail
  negative_prompt: text, logo, watermark, label, extra bottles, deformed, warped cap, oversaturated, cartoon, blurry product
  settings: width 1344, height 768 (starting value for 16:9), guidance_scale 6.5 (starting value), steps 30 (starting value), record the seed
  ```
  Why it differs: SDXL honours a negative prompt and term weights, so unwanted labels go there and the bottle colour gets a modest weight.
- **GPT Image** - labelled sections.
  ```text
  Scene: Premium product hero photograph at dawn. A wet, dark slate slab in the foreground; a misty pine forest softly blurred behind. Wide 16:9 composition with open space on the right for a headline.
  Subject: A matte sage-green insulated steel bottle with a brushed steel cap, standing upright, centre-left.
  Details: Soft directional light from the left, fine water droplets on the bottle, realistic reflections on the cap, 100mm lens at eye level, shallow depth of field. Palette: sage green, slate grey, pale morning blue.
  Constraints: The bottle surface is plain, with no text, logo or label. One bottle only. Keep the sage-green colour exactly as described.
  ```
  Why it differs: GPT Image follows labelled sections and an explicit Constraints line well; set the output size in the API call rather than in prose.
- **Gemini image** - style, subject, setting, action, composition in plain sentences.
  ```text
  A realistic commercial product photograph. The subject is a matte sage-green insulated steel bottle with a brushed steel cap. It stands upright on a wet, dark slate slab with a misty pine forest softly blurred behind it, at dawn. Soft light from the left catches fine water droplets running down the bottle. Wide 16:9 composition with the bottle centre-left at eye level and clear space on the right for a headline. The bottle has a plain surface with no writing on it.
  ```
  Why it differs: Gemini image responds to a natural scene description in the order style, subject, setting, action, composition; refine in follow-up turns rather than rewriting.

## Worked example
**Input (filled):** Brief: "Hero banner for the Ridge bottle launch. Fresh, outdoorsy, early morning, premium not rugged." Facts: matte sage green, brushed steel cap, 750 ml, no printed label in this shot. Models: Midjourney, FLUX, SDXL, GPT Image, Gemini image. Ratio: 16:9. Must not change: colour, cap finish.

**Output (abridged):**
Shot list: subject - Ridge bottle, upright; surface - wet slate; background - misty pines, blurred; light - soft dawn from left (assumed direction); lens - 100mm, eye level; palette - sage, slate, pale blue; placement - 16:9 banner, headline space right.
Midjourney: [prompt as above] Why it differs: aspect and realism controlled by `--ar`, `--raw`, low `--stylize` (starting value).
... (four more sections)
Check before running: confirm the current version supports each parameter used; generate four images per model with the same brief; compare colour against the physical sample.

## Pass / fail checks
- **Pass if:** all five prompts describe the same colour, cap, surface and light.
- **Pass if:** the FLUX prompt contains no "no ..." phrasing and the SDXL prompt has a separate negative_prompt.
- **Fail if:** aspect ratio appears only as prose in a model that uses parameters.
- **Fail if:** a numeric value is presented as a fixed default rather than a starting value.

## Variations
- **Two products:** add a second product to `{{PRODUCT_FACTS}}` and ask for relative scale and placement in every prompt.
- **Seasonal set:** keep the product block fixed and vary only setting and palette to produce a campaign of four.

## Safety and limits
Generated product images can misrepresent a real item; compare colour, size and finish with the physical product before using an image in advertising, and follow your platform's disclosure rules for AI-generated imagery.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
