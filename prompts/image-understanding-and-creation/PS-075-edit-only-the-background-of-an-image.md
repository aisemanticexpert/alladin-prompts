---
id: PS-075
title: Edit only the background of an image and preserve the subject
category: Image understanding and creation
category_slug: image-understanding-and-creation
techniques: [localised editing, preservation list, post-edit inspection]
difficulty: Advanced
best_on: [gpt-image, gemini-image, flux, stable-diffusion, midjourney]
modality: image
variables: [SOURCE_IMAGE, NEW_BACKGROUND, PRESERVE_LIST, EDIT_MASK, OUTPUT_SPEC]
keywords: [change only, preserve, unchanged, mask, report]
completeness_score: 21
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image understanding and creation"
---

# PS-075 · Edit only the background of an image and preserve the subject

> **Use it when:** you need to replace a busy background behind a person or product while keeping the subject's face, silhouette, lighting and edges exactly as they were.

**Category:** Image understanding and creation · **Technique:** Localised editing, preservation list, post-edit inspection · **Difficulty:** Advanced · **Best on:** GPT Image, Gemini image, FLUX, Stable Diffusion XL, Midjourney

## Prerequisites
- The original image at full resolution, which you own or have permission to edit (and, for a person, their consent).
- A short description of the new background, matched to the subject's existing light direction.
- A list of what must stay unchanged (face, hair edges, clothing, pose, lighting, transparency).
- Ideally a mask: white (or transparent, depending on the tool) over the background, black over the subject. Tools without masks rely on wording alone and drift more.
- A plan to compare before and after at 100 percent zoom (for example with PS-073).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_IMAGE}}` | image | yes | Original image |
| `{{NEW_BACKGROUND}}` | text | yes | Description of the replacement background |
| `{{PRESERVE_LIST}}` | list | yes | Elements that must remain unchanged |
| `{{EDIT_MASK}}` | image | no | Mask of the editable region, or "none" |
| `{{OUTPUT_SPEC}}` | text | yes | Size, format and transparency needs, for example "same size, PNG" |

## The prompt
```xml
<role>
You are a professional photo retoucher. You make one localised change and leave everything else in the image exactly as it was.
</role>

<objective>
Replace only the background of the image with: {{NEW_BACKGROUND}}. The subject must look untouched. This matters because a background edit that subtly alters a face, a hairline or a product edge produces an image that misrepresents the person or product and cannot be used.
</objective>

<audience>
The image owner, who will compare the result with the original at full zoom before publishing it.
</audience>

<context>
Editable region: the background only, as shown by the mask if one is supplied: {{EDIT_MASK}}
Output: {{OUTPUT_SPEC}}
</context>

<inputs>
<source_image>{{SOURCE_IMAGE}}</source_image>
<preserve>{{PRESERVE_LIST}}</preserve>
</inputs>

<method>
1. Identify the subject and its outline, including fine edges such as hair, fur or translucent material.
2. Change only the background region to the new background.
3. Match the new background's light direction, colour temperature and depth of field to the existing subject lighting.
4. Keep every item in the preserve list pixel-faithful, and keep the image size and framing the same.
</method>

<constraints>
- Change only the background, because any change to the subject defeats the purpose of the edit.
- Preserve the subject's face, expression, skin texture, silhouette, hair edges, clothing, pose and lighting unchanged, because small changes to a person's features alter their identity.
- Keep the original framing, crop and dimensions, because the image is going into a fixed layout.
- Keep transparent areas transparent where the output format supports it, because the image may be composited later.
- Do not add people, objects, text or logos to the background, because they were not requested.
</constraints>

<output_format>
One edited image matching {{OUTPUT_SPEC}}, same dimensions and framing as the source. If the tool can also return text, add a short report: "Changed: ...; Preserved: ...; Possible drift: ..." listing any preserved element that may have shifted.
</output_format>

<success_criteria>
At 100 percent zoom, the subject's face, edges and lighting match the original; only the background differs; dimensions are unchanged.
</success_criteria>

<if_uncertain>
If the subject's edges cannot be separated cleanly from the background (for example, flyaway hair against a similar colour), keep the original pixels near the edge and soften the new background there, rather than redrawing the edge.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Change only the background" | Global regeneration that repaints the whole image |
| "Preserve ... unchanged" | Altered face, expression or skin texture |
| "hair edges" / "silhouette" | Lost fine detail and haloed cut-out edges |
| "Match the new background's light direction" | A subject that looks pasted onto the scene |
| "mask" | Edits leaking into the subject when wording alone is used |
| "Possible drift" (report) | Silent changes nobody checks for |

## Model tuning
The examples fill the card for one edit: a head-and-shoulders portrait of a fictional consultant, Ines Calloway, photographed in a cluttered office, to be placed on a plain warm-grey studio backdrop for a company website. Light falls from the left. Output: same size, PNG.

- **GPT Image:** use the image edit endpoint with the source image and a mask (transparent where editing is allowed); state "change only" and list what must stay the same.
  ```text
  Edit: Replace only the background behind the woman with a seamless, softly lit warm-grey studio backdrop, slightly lighter on the left side to match the existing light from the left, with a gentle natural falloff.
  Keep unchanged: her face, expression, skin texture, eyes, hair and every flyaway strand at the edges, her navy blazer and white shirt, her pose, the framing and crop, and the existing lighting on her.
  Details: Keep the subject's edges natural, with no halo or outline. Match the backdrop's colour temperature to the warm light on her face. Shallow depth of field, the backdrop evenly out of focus.
  Constraints: Change nothing inside the subject. Add no objects, people, text or logos. Same dimensions as the input image.
  ```
- **Gemini image:** upload the image and describe the edit conversationally, naming what stays fixed; make follow-up edits in the same conversation rather than starting over, so the subject stays consistent.
  ```text
  Using this photo, replace only the cluttered office background with a plain, seamless warm-grey studio backdrop. Keep the woman exactly as she is: same face, expression, skin, hair and hair edges, same navy blazer and white shirt, same pose, same lighting from the left and the same framing. Light the backdrop softly from the left so it matches her, slightly brighter on the left and gently darker on the right, evenly out of focus. Do not add anything else to the image.
  ```
- **FLUX:** use a FLUX editing or inpainting model (for example a fill model with a mask, or an instruction-editing model) and write positive, specific instructions; there is no negative prompt, so state the preservation positively.
  ```text
  Replace the background with a seamless warm-grey studio backdrop, softly lit from the left with a gentle falloff to the right and evenly out of focus. The woman remains exactly as in the original photo: identical face and expression, natural skin texture, the same hair with every fine strand at the edges intact, the same navy blazer and white shirt, the same pose, the same warm light from the left, and the same framing.
  ```
- **Stable Diffusion XL (inpainting):** supply the source image and a mask covering only the background; the prompt describes the masked region, `negative_prompt` lists drift to avoid, and a moderate denoising strength limits change.
  ```text
  prompt: seamless warm grey studio backdrop, soft light from the left, gentle gradient falloff to the right, smooth, evenly out of focus, professional portrait photography background
  negative_prompt: people, faces, objects, furniture, text, logo, watermark, patterns, harsh shadows, halo, outline, blurry subject edges
  settings: inpainting model or SDXL inpaint pipeline, mask = background only (subject black), mask blur 4-8 px, denoising strength 0.75-0.9 inside mask, guidance_scale 6-7, steps 30, same width and height as the source, record the seed
  ```
- **Midjourney:** upload the photo to the editor, select only the background region, and replace the prompt with a description of the new background; check which editing features your current version supports.
  ```text
  seamless warm grey studio backdrop, soft light from the left, gentle gradient falloff to the right, smooth and evenly out of focus, professional portrait background --no objects, people, text, patterns
  ```

## Worked example
**Input (filled):** Source: 2000 x 2500 px portrait of Ines Calloway in front of shelves and a whiteboard. New background: seamless warm-grey studio backdrop, softly lit from the left. Preserve: face, expression, hair edges, navy blazer, pose, lighting, framing. Mask: background only. Output: same size, PNG.

**Output (abridged):** A 2000 x 2500 PNG with the office replaced by a smooth warm-grey backdrop that brightens slightly on the left. Report: "Changed: background only. Preserved: face, expression, blazer, pose, framing. Possible drift: three flyaway hairs on the right side are softer than in the original; check at 100 percent." Owner's comparison at full zoom confirms the face and blazer match; the hair edge is accepted after a small manual touch-up.

## Pass / fail checks
- **Pass if:** a before/after comparison at 100 percent shows the face and clothing unchanged.
- **Pass if:** dimensions and framing match the source exactly.
- **Fail if:** facial features, expression or skin texture differ from the original.
- **Fail if:** hair edges are lost, haloed, or transparent edges become opaque.

## Variations
- **Product shot:** replace the preserve list with label, logo, colour and reflections, and ask for a soft contact shadow under the product.
- **Inspection step:** feed before and after into PS-073 with the context "only the background should change" to get a written drift report.

## Safety and limits
Edit images of people only with their consent and never alter identity, body or expression; disclose edits where your platform or publisher requires it, and do not use this to create misleading images of real people.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 21/24*
