---
id: PS-152
title: Keep a character consistent across an image series
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [character bible, fixed descriptor block, reference images, one variable per image]
difficulty: Advanced
best_on: [claude, gpt, gemini, gemini-image, gpt-image, midjourney, flux]
modality: image
variables: [CHARACTER_BRIEF, REFERENCE_IMAGES, SCENE_LIST, TARGET_MODELS, STYLE_NOTES]
keywords: [verbatim, character block, reference, only the scene changes, style reference is not identity, drift]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-152 · Keep a character consistent across an image series

> **Use it when:** you need the same fictional character to appear recognisably in several images (a picture book, a brand mascot set, a comic strip) and want each model's prompts written for the way that model holds identity.

**Category:** Image and video generation studio · **Technique:** Character bible, fixed descriptor block, reference images · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (translation step); Gemini image, GPT Image, Midjourney, FLUX (generation)

## Prerequisites
- A character description: age range, build, face, hair, clothing, colours, one or two distinctive marks.
- One or more reference images of the character (a first approved render, or a drawing you own).
- A list of scenes, one line each.
- Knowledge of which consistency features your current model version offers; these change often.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CHARACTER_BRIEF}}` | text | yes | Who the character is and how they look |
| `{{REFERENCE_IMAGES}}` | list | no | File names of approved reference images, or "none yet" |
| `{{SCENE_LIST}}` | list | yes | One line per image in the series |
| `{{TARGET_MODELS}}` | list | yes | For example "Gemini image, GPT Image, Midjourney, FLUX" |
| `{{STYLE_NOTES}}` | text | yes | Medium, palette, line quality, lighting |

## The prompt
```xml
<role>
You are a character designer and prompt engineer who keeps illustrated characters on-model across long series in several image generators.
</role>

<objective>
Write a character bible and, for each target model, one complete prompt per scene, so the character stays recognisable from image to image. This matters because readers notice when a face, hair colour or outfit changes between pages, and fixing drift after the fact costs more than preventing it.
</objective>

<audience>
An illustrator or producer who will run the prompts in order, attach the reference images where the tool allows, and reject drifted images.
</audience>

<context>
How models hold identity:
- Gemini image: name the character and supply reference images; continue in the same conversation for later scenes.
- GPT Image: supply the reference image as an input image and repeat the fixed description in labelled sections; state what must stay the same.
- Midjourney: --sref carries a visual style, not a character's identity. Some versions offer a separate character or object reference feature; check whether the current version supports one before relying on it.
- FLUX: positive natural-language paragraphs; repeat the same descriptor block word for word; use an editing or reference-capable FLUX model if available.
</context>

<inputs>
<character_brief>{{CHARACTER_BRIEF}}</character_brief>
<reference_images>{{REFERENCE_IMAGES}}</reference_images>
<scene_list>{{SCENE_LIST}}</scene_list>
<target_models>{{TARGET_MODELS}}</target_models>
<style_notes>{{STYLE_NOTES}}</style_notes>
</inputs>

<method>
1. First write a character block of 40 to 60 words: fixed physical traits, outfit and colours, two distinctive marks.
2. Write a style block of 20 to 40 words from the style notes.
3. Then, for each model and each scene, combine character block + style block + scene line, packaged in the model's native form.
4. Finally list the drift checks a reviewer should run on every image.
</method>

<constraints>
- Repeat the character block verbatim in every prompt, because paraphrasing invites the model to reinterpret the character.
- Let only the scene change between prompts, because changing two things at once makes drift impossible to diagnose.
- Describe traits as concrete visual nouns and colours ("copper-red bob with a blunt fringe"), because abstract words like "quirky" are drawn differently every time.
- Tell the reader plainly that a style reference is not identity, because Midjourney users often expect --sref to lock a face.
- Label any numeric parameter as "starting value", because supported values differ by version.
</constraints>

<output_format>
1. "Character block" and "Style block" in code blocks.
2. One section per target model: a one-line setup note (references, conversation, parameters), then one code block per scene, then "Why it differs:" in one sentence.
3. "Drift checks" - 5 bullets.
</output_format>

<success_criteria>
The character block text is identical in every prompt; each model's prompt uses that model's identity mechanism; the Midjourney section states the --sref limitation.
</success_criteria>

<if_uncertain>
If no reference image exists yet, add a first step: generate a front-facing character sheet, approve one image, and use it as the reference for every later scene. If the character brief is vague on a trait, choose one, mark it "chosen", and keep it fixed.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" | Synonyms that shift hair, age or clothing |
| "character block" | Traits scattered differently across prompts |
| "Let only the scene change" | Several variables moving at once, so drift has no cause |
| "concrete visual nouns" | Abstract adjectives rendered differently each time |
| "a style reference is not identity" | False confidence that --sref keeps a face |
| "Drift checks" | Approving images without comparing them to the reference |

## Model tuning
**Translation step.** Claude: the word-count limits on the blocks are followed literally; keep them. GPT: Structured Outputs can return blocks and prompts as JSON for a pipeline. Gemini: put the identity rules in the system instruction and the scene list last.

**Generation step.** Filled for a fictional picture book, *Wren and the Lantern Market*: Wren, about nine, copper-red bob with a blunt fringe, freckles, round green glasses, mustard raincoat, red wellington boots, a small brass lantern. Style: gouache picture-book illustration, warm palette. Scene shown: "Wren buys a paper moon at a night market stall." Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **Gemini image** - attach the approved character sheet and name the character.
  ```text
  This is Wren, the girl in the attached reference image. Keep her exactly as she appears there: about nine years old, copper-red bob with a blunt fringe, freckles, round green glasses, mustard-yellow raincoat, red wellington boots, holding a small brass lantern. Gouache picture-book illustration with soft textured brushwork and a warm palette of amber, plum and teal. Wren stands at a night market stall lit by paper lanterns, reaching up to buy a glowing paper moon from a smiling stallholder. Medium shot from child height, Wren on the left third, the stall filling the right.
  ```
  Why it differs: Gemini image uses the name plus reference image to hold identity; make the next scene in the same conversation with "Now show Wren ..." so the reference stays in context.
- **GPT Image** - reference image as input, labelled sections.
  ```text
  Scene: Night market stall lit by strings of paper lanterns; a smiling stallholder behind a counter of paper moons and stars.
  Subject: Wren, the girl in the input image. About nine, copper-red bob with a blunt fringe, freckles, round green glasses, mustard-yellow raincoat, red wellington boots, small brass lantern in her left hand.
  Details: She reaches up with her right hand to take a glowing paper moon. Gouache picture-book illustration, soft textured brushwork, warm amber, plum and teal palette. Medium shot from child height, Wren on the left third.
  Constraints: Keep Wren's face, hair, glasses, coat and boots the same as in the input image. Change only the setting and her pose. No text in the image.
  ```
  Why it differs: GPT Image responds to an explicit "keep the same / change only" pairing in the Constraints section.
- **Midjourney** - character block in prose; --sref for the book's style only.
  ```text
  gouache picture-book illustration of a nine-year-old girl with a copper-red bob and blunt fringe, freckles, round green glasses, mustard-yellow raincoat and red wellington boots, holding a small brass lantern, reaching up to buy a glowing paper moon at a night market stall lit by paper lanterns, smiling stallholder, warm amber plum and teal palette, medium shot from child height --ar 4:3 --sref [URL of an approved style image] --stylize 150 --no text
  ```
  Why it differs: `--sref` keeps the brushwork and palette, not Wren's face; if your version offers a character or omni reference feature, add it per its documentation, otherwise expect to curate for likeness. `--stylize 150` is a starting value.
- **FLUX** - one positive paragraph, character first and word for word each time.
  ```text
  Wren, a nine-year-old girl with a copper-red bob and a blunt fringe, freckles, round green glasses, a mustard-yellow raincoat and red wellington boots, holding a small brass lantern in her left hand. She stands at a night market stall lit by strings of paper lanterns and reaches up with her right hand to take a glowing paper moon from a smiling stallholder. Gouache picture-book illustration with soft textured brushwork, warm palette of amber, plum and teal. Medium shot from child height, Wren on the left third of a 4:3 frame, clean background areas free of lettering.
  ```
  Why it differs: FLUX has no negative prompt, so "free of lettering" replaces "no text"; consistency depends on repeating the same opening sentence, or on a reference-capable FLUX editing model where available.

## Worked example
**Input (filled):** Character brief: as above. References: wren_sheet_v3.png. Scenes: 1) buys a paper moon; 2) chases a lantern down a rainy lane; 3) asleep by the window. Models: Gemini image, GPT Image, Midjourney, FLUX. Style: gouache, warm.

**Output (abridged):**
Character block: "Wren, a nine-year-old girl with a copper-red bob and a blunt fringe, freckles, round green glasses, a mustard-yellow raincoat and red wellington boots, holding a small brass lantern."
Gemini image - Setup: attach wren_sheet_v3.png, one conversation for all three scenes. Scene 1: [as above]. Scene 2: "Now show Wren, unchanged, running down a narrow rainy lane after a floating lantern..." Why it differs: identity held by name and reference.
Drift checks: fringe shape; glasses colour and shape; coat colour; boot colour; lantern present in the correct hand.

## Pass / fail checks
- **Pass if:** the character block is byte-identical across all prompts.
- **Pass if:** the Midjourney section says --sref controls style, not identity.
- **Fail if:** a scene prompt changes outfit, age or hair without the brief asking for it.
- **Fail if:** abstract trait words ("cute", "quirky") replace visual descriptions.

## Variations
- **Outfit change:** add a second, dated character block ("winter outfit") and switch blocks deliberately, never mid-series.
- **Two characters:** give each a block and a fixed screen side, and name both in every prompt.

## Safety and limits
Use this for fictional characters or for people who have given consent; do not use reference images to reproduce a real person's likeness or a copyrighted character without permission.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
