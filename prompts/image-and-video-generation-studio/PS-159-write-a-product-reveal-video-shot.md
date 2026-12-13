---
id: PS-159
title: Write a product reveal video shot for Veo, Sora and Runway
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [shot formula, one camera move, palette anchoring, parameters over prose]
difficulty: Intermediate
best_on: [claude, gpt, gemini, veo, sora, runway]
modality: video
variables: [PRODUCT_BRIEF, REVEAL_IDEA, TARGET_MODELS, DURATION_AND_FORMAT, PALETTE]
keywords: [one camera move, one subject action, cinematography first, positive phrasing, API parameters, palette]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-159 · Write a product reveal video shot for Veo, Sora and Runway

> **Use it when:** you need a single short reveal shot of a product (an ad sting, a launch teaser) and want the brief written the way each video model reads a shot.

**Category:** Image and video generation studio · **Technique:** Shot formula, one camera move, palette anchoring · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); Veo, Sora, Runway (generation)

## Prerequisites
- Product facts: shape, colours, material, finish, size relative to a hand.
- The reveal idea in one sentence (what hides the product, and how it appears).
- Duration and aspect ratio of the placement.
- Three to five palette colours.
- Knowledge of the duration, size and audio options your current model versions accept.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PRODUCT_BRIEF}}` | text | yes | Product facts that must appear correctly |
| `{{REVEAL_IDEA}}` | text | yes | How the product is revealed |
| `{{TARGET_MODELS}}` | list | yes | "Veo, Sora, Runway" |
| `{{DURATION_AND_FORMAT}}` | text | yes | For example "8 seconds, 16:9" |
| `{{PALETTE}}` | list | yes | 3-5 colours |

## The prompt
```xml
<role>
You are a commercial director and prompt engineer who writes single-shot product reveals for text-to-video models. You think in one camera move, one action and controlled light.
</role>

<objective>
Turn the product brief and reveal idea into one complete, model-native shot prompt per target video model. This matters because video models handle one clear move and one clear action far better than a crowded paragraph, and each model expects the shot described in a different order and with different controls.
</objective>

<audience>
A marketing producer who will run each prompt, compare clips and pick one for the launch post.
</audience>

<context>
- Veo: [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]; sound on separate lines such as "SFX:" and "Ambient noise:".
- Sora: brief it like a cinematographer; one camera move and one subject action per shot; name 3-5 palette colours; duration and size are API parameters, not prose.
- Runway: "[camera] shot of [subject] [action] in [environment]", then style; positive phrasing only.
</context>

<inputs>
<product_brief>{{PRODUCT_BRIEF}}</product_brief>
<reveal_idea>{{REVEAL_IDEA}}</reveal_idea>
<target_models>{{TARGET_MODELS}}</target_models>
<duration_and_format>{{DURATION_AND_FORMAT}}</duration_and_format>
<palette>{{PALETTE}}</palette>
</inputs>

<method>
1. First define the shot: start frame, the single camera move, the single subject action, end frame.
2. Fix the product description in one sentence that every prompt repeats.
3. Then write one prompt per model in its native order.
4. Finally note the settings each model needs outside the prompt.
</method>

<constraints>
- Use one camera move and one subject action, because extra moves in a short clip produce jittery, unreadable motion.
- Keep the product description identical across prompts, because the producer is comparing models, not products.
- Write in positive terms, because these models follow described states better than prohibitions.
- Put duration, size and aspect in parameters or settings where the model has them, because prose about length is not a reliable control.
- End on a clear hero frame of the product, because the last frame is what viewers remember and what thumbnails use.
- Label numeric settings as "starting value", because accepted values vary by version.
</constraints>

<output_format>
1. "Shot definition" - start frame, camera move, action, end frame (4 lines).
2. One section per model: complete prompt in a code block, "Settings:" line, then "Why it differs:" in one sentence.
3. "Review checklist" - 3 bullets.
</output_format>

<success_criteria>
Each prompt contains exactly one camera move and one action, the same product sentence, and ends on a hero frame; Sora duration and size appear only as parameters.
</success_criteria>

<if_uncertain>
If the reveal idea needs two moves (for example push in and orbit), keep the more important one and suggest the other as a second shot.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "one camera move and one subject action" | Overloaded shots with wobbling, confused motion |
| "identical across prompts" | Comparisons that change the product |
| "positive terms" | Models reacting to the objects named in prohibitions |
| "API parameters, not prose" | Asking for "8 seconds" in words while the clip length is set elsewhere |
| "hero frame" | Clips that end mid-motion with no usable final image |
| "3-5 palette colours" | Colour drift and muddy grading |

## Model tuning
**Translation step.** Claude: keep the shot definition step first; it plans then writes. GPT: low `text.verbosity` keeps settings lines terse. Gemini: put the model rules in the system instruction and the brief last.

**Generation step.** Filled for a fictional headphone brand, **Auralee**, model "Drift": matte charcoal over-ear headphones with copper hinges. Reveal: a slow push-in as drifting fog clears from the product on a plinth. 8 seconds, 16:9. Palette: charcoal, copper, smoke grey, deep teal. Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **Veo** - formula order, sound lines separate.
  ```text
  Slow, steady push-in from a medium shot to a close-up, low angle. Matte charcoal over-ear headphones with copper hinges rest on a dark stone plinth. Soft fog drifts away from the headphones, revealing them gradually until they stand fully clear. A dark studio with a deep teal backdrop and a single warm copper rim light from behind. Premium, moody commercial style, smoke-grey haze, rich contrast, ending on a crisp, still hero frame of the headphones.
  SFX: a low, soft whoosh as the fog clears.
  Ambient noise: a quiet, deep studio hum.
  ```
  Settings: set aspect ratio and length in the tool; check whether your Veo version generates audio.
  Why it differs: Veo follows the cinematography-first formula and reads sound from labelled `SFX:` and `Ambient noise:` lines.
- **Sora** - cinematographer brief; duration and size as parameters.
  ```text
  A premium product reveal in a dark studio.
  Camera: Low-angle medium shot, slow push-in to a close-up. One move only.
  Subject: Matte charcoal over-ear headphones with copper hinges on a dark stone plinth.
  Action: Soft fog drifts away from the headphones until they stand fully clear, then everything settles into a still hero frame.
  Lighting and palette: Single warm copper rim light from behind; palette of charcoal, copper, smoke grey and deep teal.
  Mood: Calm, confident, high-end.
  ```
  Settings: `size: 1280x720`, `seconds: 8` (starting values; use the sizes and durations your Sora version accepts).
  Why it differs: Sora takes length and resolution as API parameters, and the named palette keeps colour consistent through the clip.
- **Runway** - "[camera] shot of [subject] [action] in [environment]", positive phrasing.
  ```text
  Slow push-in low-angle shot of matte charcoal over-ear headphones with copper hinges emerging as soft fog drifts away in a dark studio with a deep teal backdrop. Warm copper rim light, smoke-grey haze, premium commercial look, ending on the headphones fully clear and still.
  ```
  Settings: choose duration and aspect in the Runway interface (starting value: the shortest duration that fits the reveal).
  Why it differs: Runway reads the one-sentence camera-subject-action-environment pattern and responds to positive descriptions.

## Worked example
**Input (filled):** Product: Auralee Drift, matte charcoal, copper hinges, over-ear. Reveal: fog clears during a push-in. Models: Veo, Sora, Runway. Format: 8 seconds, 16:9. Palette: charcoal, copper, smoke grey, deep teal.

**Output (abridged):**
Shot definition: Start - plinth in fog, product hidden; Camera move - slow push-in, medium to close-up; Action - fog drifts away; End - still hero frame, product fully clear.
Veo / Sora / Runway: [prompts as above, each with Settings and Why it differs].
Review checklist: copper hinges visible and correct colour; one smooth move without cuts; final second is a stable hero frame.

## Pass / fail checks
- **Pass if:** each prompt has a single camera move and a single action.
- **Pass if:** the Sora section gives `size` and `seconds` as parameters, not in the prompt text.
- **Fail if:** a prompt adds an orbit, a cut or a second product action.
- **Fail if:** the product description differs between models.

## Variations
- **Vertical teaser:** change the format to 9:16 and frame the product higher in the shot to leave room for captions below.
- **From a still:** generate the hero frame first as an image (PS-151), then animate it with PS-161.

## Safety and limits
Make sure the generated product matches the real one in colour, finish and features before publishing, and follow your platform's labelling rules for AI-generated video.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
