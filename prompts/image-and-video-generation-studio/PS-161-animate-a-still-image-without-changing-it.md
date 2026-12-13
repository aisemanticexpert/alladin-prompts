---
id: PS-161
title: Animate a still image without changing it
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [motion-only prompting, preservation list, subtle motion budget, image-to-video]
difficulty: Intermediate
best_on: [claude, gpt, gemini, runway, veo, sora]
modality: video
variables: [IMAGE_DESCRIPTION, MOTION_IDEA, PRESERVE_LIST, TARGET_MODELS, CLIP_SETTINGS]
keywords: [motion only, the image already shows, preserve, subtle, one camera move, first frame]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-161 · Animate a still image without changing it

> **Use it when:** you have an approved still (a product shot, an illustration, a poster) and want gentle motion added while the composition, colours and details stay as they are.

**Category:** Image and video generation studio · **Technique:** Motion-only prompting, preservation list · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); Runway, Veo, Sora (generation)

## Prerequisites
- The approved still image at the resolution and aspect ratio you need.
- A plain description of what the image shows (so the text model can reason about it; the video model sees the image itself).
- The motion idea: what moves, how much, and any camera move.
- A list of what must not change: product shape, logo, faces, colours, text.
- Knowledge of how each tool accepts an input image and what sizes and durations it supports.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{IMAGE_DESCRIPTION}}` | text | yes | What the still shows, for planning |
| `{{MOTION_IDEA}}` | text | yes | What should move and how |
| `{{PRESERVE_LIST}}` | list | yes | Elements that must stay unchanged |
| `{{TARGET_MODELS}}` | list | yes | "Runway, Veo, Sora" |
| `{{CLIP_SETTINGS}}` | text | yes | Duration and aspect, for example "5 seconds, 4:5" |

## The prompt
```xml
<role>
You are a motion designer and prompt engineer who brings approved stills to life with restrained motion in image-to-video models.
</role>

<objective>
Write one complete, model-native image-to-video prompt per target model that adds the requested motion while keeping the still's composition, colours and details unchanged. This matters because the still has already been approved; a clip that redraws the product or face, shifts colours or invents new objects sends the work back to approval.
</objective>

<audience>
A social media designer who will upload the still to each tool, run the prompt and compare the clip's first and last frames with the original.
</audience>

<context>
- Runway image-to-video: the image already shows the scene, so describe motion only (camera and subject movement), in positive phrasing; re-describing the scene can make the model change it.
- Veo image-to-video: the image is the starting frame; describe the motion, camera and ambience using the cinematography-first order, plus SFX and ambient lines if audio is wanted.
- Sora: attach the still as the input reference; brief one camera move and one subject action; duration and size are API parameters.
</context>

<inputs>
<image_description>{{IMAGE_DESCRIPTION}}</image_description>
<motion_idea>{{MOTION_IDEA}}</motion_idea>
<preserve_list>{{PRESERVE_LIST}}</preserve_list>
<target_models>{{TARGET_MODELS}}</target_models>
<clip_settings>{{CLIP_SETTINGS}}</clip_settings>
</inputs>

<method>
1. First split the motion idea into at most one camera move and two small environmental motions (steam, light, fabric, leaves).
2. Mark which elements must stay still or rigid (product, text, logo, face shape).
3. Then write one prompt per model: motion only for Runway; motion plus camera and sound lines for Veo; a short cinematographer brief for Sora.
4. Finally list the frame checks to run on each clip.
</method>

<constraints>
- Describe motion only for Runway, because the image already shows the scene and re-describing it invites changes.
- Keep motion subtle and slow, because large motion forces the model to invent unseen parts of the image.
- Use one camera move at most, because combined moves distort edges and text.
- State the preserved elements positively ("the label stays sharp and unchanged"), because these models follow described states better than prohibitions.
- Keep the clip short, because drift from the first frame grows with length.
- Label numeric settings as "starting value", because accepted durations and sizes vary by version.
</constraints>

<output_format>
1. "Motion plan" - camera move, environmental motions, rigid elements (3 lines).
2. One section per model: setup note (how to attach the image), complete prompt in a code block, "Settings:" line, then "Why it differs:" in one sentence.
3. "Frame checks" - 4 bullets.
</output_format>

<success_criteria>
The Runway prompt contains no scene description, only motion; every prompt keeps the preserved elements unchanged in positive terms; no prompt has more than one camera move.
</success_criteria>

<if_uncertain>
If the motion idea requires showing something not in the image (a new side of the product, a person entering), say that image-to-video will have to invent it, and recommend generating a new still first.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "motion only" | Runway redrawing a scene it was told about again |
| "the image already shows the scene" | Prompts that repeat the image description |
| "subtle and slow" | Large motion that invents unseen surfaces |
| "one camera move" | Warped edges and smeared text from combined moves |
| "stays sharp and unchanged" | Labels, logos and faces morphing |
| "first and last frames" | Approving clips without checking drift |

## Model tuning
**Translation step.** Claude: the image description is only for planning; tell it so, as the context does. GPT: low `text.verbosity`. Gemini: keep the rules in the system instruction, the description and motion idea last.

**Generation step.** Filled for a fictional cafe brand, **Lumen & Leaf**: an approved still of a ceramic matcha cup on a sunlit wooden table, a paper menu card beside it reading "Spring Menu", a window behind. Motion: steam rising, light shifting slightly, slow push-in. 5 seconds, 4:5. Values marked "starting value" are suggestions; check the current model version's supported parameters and image-input options.

- **Runway** - upload the still; motion only.
  ```text
  Slow, gentle push-in. Thin wisps of steam rise and curl from the cup. Soft sunlight shifts slightly across the table as if a cloud passes. The cup, the menu card and its lettering stay crisp and still.
  ```
  Settings: image-to-video with the still as the first frame; duration 5 seconds (starting value), aspect from the image.
  Why it differs: Runway already sees the scene, so the prompt names only movement and what stays still.
- **Veo** - the still as the starting image; motion, camera and ambience.
  ```text
  Slow, steady push-in from the current framing. Fine steam rises and curls gently from the matcha cup. Warm morning sunlight drifts softly across the wooden table. The cup, the menu card and its printed lettering remain exactly as in the image, sharp and unmoving. Calm, quiet cafe morning.
  Ambient noise: faint cafe murmur and a soft clink of cups in the distance.
  ```
  Settings: image-to-video mode with the still attached; set duration and aspect in the tool (starting value: the shortest length available).
  Why it differs: Veo follows the cinematography-first order and accepts an ambient sound line alongside the motion.
- **Sora** - attach the still as the input reference; one move, one action.
  ```text
  Animate the reference image with restrained motion.
  Camera: Slow push-in from the current framing. One move only.
  Action: Thin steam rises and curls from the cup; sunlight shifts slightly across the table.
  Keep: The cup, the menu card and its lettering exactly as in the reference image, sharp and still. Same colours: matcha green, warm oak, cream, soft morning gold.
  Mood: Calm, unhurried morning.
  ```
  Settings: input reference = the approved still; `size` matching the still's orientation, `seconds: 5` (starting values; check current requirements for reference images).
  Why it differs: Sora takes the still as an input reference and length and size as parameters; the named palette guards against colour drift.

## Worked example
**Input (filled):** Image: matcha cup on oak table, "Spring Menu" card, window light. Motion: steam, light shift, slow push-in. Preserve: cup shape and glaze, menu card text, table grain, colours. Models: Runway, Veo, Sora. Settings: 5 seconds, 4:5.

**Output (abridged):**
Motion plan: Camera - slow push-in; Environment - steam, light shift; Rigid - cup, menu card text.
Runway / Veo / Sora: [prompts as above].
Frame checks: first frame matches the still; "Spring Menu" readable in the last frame; cup outline unchanged; no new objects appear.

## Pass / fail checks
- **Pass if:** the Runway prompt contains only motion and rigid-element statements.
- **Pass if:** each prompt has at most one camera move.
- **Fail if:** a prompt re-describes the whole scene for Runway.
- **Fail if:** the clip's lettering or product shape changes and the prompt did not state it stays still.

## Variations
- **Cinemagraph loop:** ask for no camera move and a single repeating motion (steam only) so the clip can loop.
- **Illustration:** for a drawn still, add "keep the line work and brush texture unchanged" to the rigid elements.

## Safety and limits
Animate only images you own or are licensed to use, and do not animate photos of real people without their consent.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
