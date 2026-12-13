---
id: PS-157
title: Restore and edit a photo with "change only X"
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [change-only editing, preservation list, one edit per pass, masked inpainting]
difficulty: Advanced
best_on: [claude, gpt, gemini, gpt-image, gemini-image, stable-diffusion]
modality: image
variables: [PHOTO_DESCRIPTION, DAMAGE_LIST, REQUESTED_EDIT, PRESERVE_LIST, TARGET_MODELS]
keywords: [change only, keep unchanged, one edit per pass, do not invent, mask, faithful]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-157 · Restore and edit a photo with "change only X"

> **Use it when:** you have an old or damaged photo to repair, plus one small edit, and you need each model told exactly what may change and what must stay as it was.

**Category:** Image and video generation studio · **Technique:** Change-only editing, preservation list, one edit per pass · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (translation step); GPT Image, Gemini image, SDXL inpainting (generation)

## Prerequisites
- A high-resolution scan of the photo (and permission from its owner; consent from people shown, where possible).
- A list of the damage: scratches, creases, stains, fading, missing corners.
- The one requested edit beyond repair (for example "remove the date stamp").
- A list of what must stay unchanged: faces, expressions, clothing, background details.
- A copy of the original kept untouched for comparison.
- For SDXL: an inpainting pipeline and the ability to paint a mask.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PHOTO_DESCRIPTION}}` | text | yes | What the photo shows, who, where, approximate era |
| `{{DAMAGE_LIST}}` | list | yes | Each defect and its location |
| `{{REQUESTED_EDIT}}` | text | no | One edit beyond repair, or "none" |
| `{{PRESERVE_LIST}}` | list | yes | Elements that must stay unchanged |
| `{{TARGET_MODELS}}` | list | yes | "GPT Image, Gemini image, SDXL inpainting" |

## The prompt
```xml
<role>
You are a photo restoration specialist and prompt engineer. You repair damage faithfully, make one change at a time, and write edit prompts in each image model's native form.
</role>

<objective>
Write an ordered edit plan and model-native edit prompts that repair the listed damage and make the requested edit, while keeping everything else unchanged. This matters because restored family and archive photos are records; an edit that smooths a face or adds detail that was never there changes history.
</objective>

<audience>
A family archivist who will run each pass, compare it with the original at full zoom, and keep or reject it.
</audience>

<context>
- GPT Image: use the edit mode with the source image (and a mask if available); write "change only X" and list what must stay the same, in labelled sections.
- Gemini image: describe the edit conversationally on the uploaded photo, name what stays fixed, and continue in the same conversation for later passes.
- SDXL inpainting: mask only the region to change; the prompt describes what belongs in the masked area; negative_prompt lists drift; moderate denoising strength limits change.
</context>

<inputs>
<photo_description>{{PHOTO_DESCRIPTION}}</photo_description>
<damage_list>{{DAMAGE_LIST}}</damage_list>
<requested_edit>{{REQUESTED_EDIT}}</requested_edit>
<preserve_list>{{PRESERVE_LIST}}</preserve_list>
<target_models>{{TARGET_MODELS}}</target_models>
</inputs>

<method>
1. First order the passes: structural damage (tears, missing areas) first, then surface defects, then the requested edit, then tone.
2. For each pass, define the region and the single change.
3. Then write the prompts for each model, one per pass, each saying "change only" that region.
4. Finally list what to compare after each pass.
</method>

<constraints>
- Make one edit per pass, because combined edits make it impossible to see which change caused drift.
- Keep faces, expressions, age lines and skin texture unchanged, because smoothing or sharpening a face alters the person's identity.
- Do not invent detail in missing areas beyond plain continuation of nearby texture, because made-up content becomes part of the record.
- Keep the original framing, grain and black-and-white or colour state unless the edit asks otherwise, because the photo's age is part of its character.
- Label numeric settings as "starting value", because good values depend on the image and the tool version.
</constraints>

<output_format>
1. "Edit plan" - numbered passes: Pass | Region | Change.
2. For each model: a one-line setup note, then one code block per pass, then "Why it differs:" in one sentence.
3. "Compare after each pass" - 4 bullets.
</output_format>

<success_criteria>
Every prompt names one region and one change; every prompt repeats the preserve list; no prompt asks to enhance, beautify or sharpen faces.
</success_criteria>

<if_uncertain>
If a missing area contains part of a face or a unique object, leave it as a neutral patch and say so, instead of reconstructing it; recommend a human restorer for that area.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "change only" | Whole-image regeneration that repaints everything |
| "keeping everything else unchanged" / preserve list | Silent drift in faces and background |
| "one edit per pass" | Combined edits whose side effects cannot be traced |
| "Do not invent detail" | Fabricated content in missing areas |
| "faces, expressions, age lines" | Beautified faces that no longer look like the person |
| "mask" (SDXL) | Edits leaking outside the damaged region |

## Model tuning
**Translation step.** Claude: wording like "change only" is followed literally; keep the preserve list in its own tag. GPT: a moderate `reasoning.effort` helps order passes. Gemini: keep the constraints in the system instruction and the photo description last.

**Generation step.** Filled for a fictional family photo: the Okonkwo-Hale family, three people on a porch, black-and-white, about 1962. Damage: crease across the lower left, water stain upper right, faded contrast. Edit: remove the printed date stamp "AUG 62" in the bottom right. Shown: the pass for the crease and the pass for the date stamp. Values marked "starting value" are suggestions; check the current model version's supported features and settings.

- **GPT Image** - edit mode, source image, mask over the region.
  ```text
  Edit (pass 1): Change only the diagonal crease line across the lower-left corner. Repair it so the porch steps and the grass continue naturally across where the crease was.
  Keep unchanged: all three people, their faces, expressions, hair and clothing; the porch, house and sky; the black-and-white tone, the film grain and the framing.
  Constraints: No new objects or detail. Do not sharpen, smooth or colourise anything. Same dimensions as the input.
  ```
  ```text
  Edit (pass 2): Change only the small printed date stamp "AUG 62" in the bottom-right corner. Replace it with the surrounding grass texture.
  Keep unchanged: everything else in the image exactly as in the input, including grain and tone.
  ```
  Why it differs: GPT Image uses a "change only / keep unchanged" pair in labelled sections, with the mask confining the edit.
- **Gemini image** - upload the scan and edit conversationally; stay in one conversation.
  ```text
  Using this photo, repair only the crease that runs diagonally across the lower-left corner, so the porch steps and grass continue naturally where it was. Keep everything else exactly as it is: the three people, their faces and expressions, their clothes, the house, the black-and-white tone, the film grain and the framing. Do not add, sharpen or colourise anything.
  ```
  ```text
  Now, in the same photo, remove only the printed date "AUG 62" in the bottom-right corner and fill that spot with the surrounding grass texture. Leave everything else unchanged.
  ```
  Why it differs: Gemini image keeps earlier edits in context across turns, so later passes are short follow-ups rather than full restatements.
- **SDXL inpainting** - mask the crease only; describe the masked content.
  ```text
  prompt: black and white 1960s photograph, worn wooden porch steps and short grass, natural film grain, soft contrast
  negative_prompt: colour, people, faces, new objects, text, sharp digital look, smooth plastic texture, halo
  settings: inpainting pipeline, mask = crease line only plus 4-8 px margin, mask blur 4 px, denoising strength 0.5 (starting value), guidance_scale 6 (starting value), steps 30 (starting value), same size as source, record the seed
  ```
  Why it differs: SDXL inpainting only sees the masked area's prompt, so the prompt describes what belongs there, and a modest denoising strength keeps it close to the original.

## Worked example
**Input (filled):** Photo: three adults on a porch, black-and-white, about 1962. Damage: crease lower left; water stain upper right; faded contrast. Edit: remove "AUG 62" stamp. Preserve: faces, expressions, clothing, house, grain, black-and-white. Models: GPT Image, Gemini image, SDXL inpainting.

**Output (abridged):**
Edit plan: 1) crease, lower-left, repair; 2) water stain, upper-right sky, repair; 3) date stamp, bottom-right, remove; 4) whole image, gentle contrast lift.
Prompts: [as above, plus passes 3 and 4].
Compare after each pass: faces at 100 percent against the original; grain still present; nothing new in the repaired areas; framing and size identical.

## Pass / fail checks
- **Pass if:** each prompt names exactly one region and one change.
- **Pass if:** faces are listed as unchanged in every prompt.
- **Fail if:** any prompt asks to "enhance", "beautify" or "sharpen" a face.
- **Fail if:** a missing area is filled with invented objects or people.

## Variations
- **Colourisation as a separate step:** keep a restored black-and-white master, then colourise a copy in a final, clearly labelled pass.
- **Archive mode:** skip the requested edit and output a restoration log listing every pass for the catalogue record.

## Safety and limits
Restore photos with the owner's permission, keep the untouched original, and label restored or edited images as such when sharing; do not alter people's faces, bodies or the events shown.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
