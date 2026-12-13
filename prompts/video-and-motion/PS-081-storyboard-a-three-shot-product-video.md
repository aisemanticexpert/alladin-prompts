---
id: PS-081
title: Storyboard a three-shot product video from verified features
category: Video and motion
category_slug: video-and-motion
techniques: [shot specification, feature grounding, continuity sheet]
difficulty: Intermediate
best_on: [veo, sora, runway, claude, gpt, gemini]
modality: video
variables: [PRODUCT_NAME, VERIFIED_FEATURES, AUDIENCE, BRAND_LOOK, TOTAL_SECONDS]
keywords: [only, verified, continuity, duration, one camera move, do not invent]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Video and motion"
---

# PS-081 · Storyboard a three-shot product video from verified features

> **Use it when:** you want a short product video storyboard that a human crew or a video model can produce, and every feature shown must actually exist.

**Category:** Video and motion · **Technique:** Shot specification, feature grounding, continuity sheet · **Difficulty:** Intermediate · **Best on:** Veo, Sora, Runway (generation); Claude, GPT, Gemini (planning)

## Prerequisites
- A list of product features confirmed by the product owner (release notes or a feature sheet), not marketing hopes.
- Brand look: colours, typography for on-screen text, mood.
- Target audience and where the video will run (aspect ratio).
- Total length; this card assumes three shots.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PRODUCT_NAME}}` | text | yes | Product name as it should appear on screen |
| `{{VERIFIED_FEATURES}}` | list | yes | Features confirmed by the product owner |
| `{{AUDIENCE}}` | text | yes | Who watches and where (platform, aspect ratio) |
| `{{BRAND_LOOK}}` | text | yes | Palette, type, mood, any reference images |
| `{{TOTAL_SECONDS}}` | number | yes | Total runtime, for example 24 |

## The prompt
```xml
<role>
You are a commercial director and storyboard artist who writes shot lists that a crew or a generative video model can produce without guessing.
</role>

<objective>
Write a three-shot storyboard for {{PRODUCT_NAME}} totalling {{TOTAL_SECONDS}} seconds, showing only verified features, so the video can be produced quickly and approved without a claims review failing it later.
</objective>

<audience>
Production: a video producer and a generative-video operator. Viewers: {{AUDIENCE}}.
</audience>

<context>
Brand look: {{BRAND_LOOK}}
</context>

<inputs>
<verified_features>{{VERIFIED_FEATURES}}</verified_features>
</inputs>

<method>
1. First, pick the one or two verified features that tell the clearest story in {{TOTAL_SECONDS}} seconds.
2. Then plan three shots with a beginning (problem or setting), middle (feature in use), end (result and product name).
3. For each shot, specify duration, framing, one camera move, subject action, setting, lighting, sound, on-screen text and continuity notes.
4. Finally, list everything a reviewer must check before release.
</method>

<constraints>
- Show only features in the verified list, because an invented interface function becomes a false advertising claim once published.
- Do not invent outcome statistics ("saves 3 hours a week") or testimonials, because they need evidence you do not have.
- Use one camera move and one main subject action per shot, because video models and crews both execute single clear actions better.
- Keep on-screen text under 7 words per shot and on screen for at least 2 seconds, so it can be read.
- Describe what should appear rather than what should not, because several video models cannot parse negatives.
- Durations must add up to exactly {{TOTAL_SECONDS}} seconds.
</constraints>

<output_format>
1. "Storyboard": a table with columns Shot | Duration (s) | Framing and camera move | Subject and action | Setting and light | Sound (dialogue, SFX, ambient) | On-screen text | Feature shown (quote from verified list).
2. "Continuity sheet": bullets for character appearance, wardrobe, props, device UI colours, time of day.
3. "Review list": up to five checks for the producer.
</output_format>

<success_criteria>
Every "Feature shown" cell quotes the verified list; durations sum correctly; each shot has exactly one camera move; no statistic or testimonial appears.
</success_criteria>

<if_uncertain>
If the verified list is too thin to fill the runtime, use the extra time for setting and result shots rather than new features, and say so. If a feature's on-screen behaviour is unclear, mark it "UI to confirm with product team".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only verified features" | An interface function that does not exist, the classic failure |
| "Do not invent outcome statistics" | Unsupported claims that legal will strike |
| "one camera move and one main subject action" | Muddled shots where the model blends three motions |
| "Continuity sheet" | The character's jacket or phone changing between shots |
| "Durations must add up to exactly" | Storyboards that run long and get cut badly |
| "Describe what should appear" | Negatives such as "no clutter" that video models misread |

## Model tuning
Generate each shot as a separate clip and edit them together; keep the continuity sheet text identical in every prompt. Check current clip-length limits for your model version.

- **Veo** (formula: cinematography + subject + action + context + style, with dialogue in quotes and SFX lines). Shot 2:
```text
Medium close-up, slow push-in. A receptionist in her thirties with short dark curls and a mustard cardigan sits at a light-oak front desk and taps a tablet showing the HarborDesk calendar in teal and white; a new appointment slides into the 2 p.m. slot and turns teal. Bright, modern dental clinic reception, soft morning daylight from a window on the left, a potted fern behind her. Clean commercial style, shallow depth of field, warm natural colour.
She says, smiling: "Booked. Two o'clock."
SFX: a soft single chime as the slot fills.
Ambient noise: quiet waiting-room murmur, faint keyboard clicks.
```
- **Sora** (brief a cinematographer; duration and size are API parameters, one move, 3-5 palette colours). API: `model` per your account, `seconds: "8"`, `size: "1280x720"` (or vertical size for social). Prompt for shot 2:
```text
Style: clean modern commercial, natural daylight, shallow depth of field.
Scene: a bright dental clinic reception with a light-oak desk and a potted fern.
Subject: a receptionist in her thirties, short dark curls, mustard cardigan.
Camera: medium close-up, slow push-in from chest height.
Action: she taps a tablet; a new appointment slides into the 2 p.m. slot and turns teal.
Palette: teal, white, light oak, mustard, soft green.
Mood: calm, competent, reassuring.
Dialogue: Receptionist: "Booked. Two o'clock."
Sound: soft chime as the slot fills; quiet waiting-room murmur.
```
- **Runway** ("[camera] shot of [subject] [action] in [environment]", positive phrasing; for image-to-video describe motion only). Text-to-video: `Slow push-in medium close-up shot of a receptionist in a mustard cardigan tapping a tablet as a teal appointment slot fills, in a bright modern dental reception with soft morning daylight and a calm, clean commercial look.` Image-to-video from an approved still: `Slow push-in. The receptionist taps the tablet once and smiles; the 2 p.m. slot fills with teal.`
- **Claude / GPT / Gemini (planning the storyboard):** run the card prompt as written. GPT: `reasoning.effort` low, Structured Outputs with a `shots[]` array if a tool consumes it. Gemini: feature list first, instructions after; default temperature.

## Worked example
**Input (filled):** Product: HarborDesk (scheduling app for small clinics). Verified features: "drag-and-drop rescheduling", "automatic SMS reminder 24 hours before", "colour-coded calendar by clinician". Audience: clinic owners, LinkedIn, 16:9. Brand: teal, white, light oak; calm. Total: 24 seconds.

**Output (abridged):**

| Shot | Duration (s) | Framing and camera move | Subject and action | Setting and light | Sound | On-screen text | Feature shown |
|---|---|---|---|---|---|---|---|
| 1 | 7 | Wide, static | Receptionist answers phone while a patient waits | Busy reception, morning daylight | Phone ring; murmur | "Monday, 8:58 a.m." | none (setting) |
| 2 | 9 | Medium close-up, slow push-in | She drags a booking to 2 p.m.; slot turns teal | Same desk | "Booked. Two o'clock."; chime | "Drag. Drop. Done." | "drag-and-drop rescheduling" |
| 3 | 8 | Close-up on patient's phone, slow pull-back | Patient reads reminder text, smiles | Patient's kitchen, next day | Text tone | "HarborDesk" | "automatic SMS reminder 24 hours before" |

Continuity sheet: receptionist in mustard cardigan in shots 1-2; tablet UI teal and white; patient in grey jumper.
Review list: confirm SMS wording on screen matches the product's real template; confirm drag gesture matches the real UI.

## Pass / fail checks
- **Pass if:** each feature cell quotes the verified list and durations total 24.
- **Pass if:** each shot has one camera move.
- **Fail if:** the video shows an AI assistant, payment screen or any feature not in the list.
- **Fail if:** on-screen text includes a time-saving statistic.

## Variations
- **Vertical social cut:** add `{{ASPECT}}` 9:16, tighten framing to close-ups, and move on-screen text to the upper third.
- **Five-shot version:** extend the method to five beats and require a continuity row per shot.
- **Live-action crew:** replace the model prompts with a call sheet: cast, props, locations, lens.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
