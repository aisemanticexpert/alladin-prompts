---
id: PS-156
title: Make a thumbnail that reads at small size
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [one focal subject, squint test, high contrast composition, text-safe zone]
difficulty: Intermediate
best_on: [claude, gpt, gemini, gpt-image, midjourney, flux]
modality: image
variables: [VIDEO_TOPIC, HOOK, THUMBNAIL_TEXT, TARGET_MODELS, CHANNEL_STYLE]
keywords: [one focal subject, small size, high contrast, three words or fewer, text-safe zone, squint test]
completeness_score: 21
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-156 · Make a thumbnail that reads at small size

> **Use it when:** you need a video or article thumbnail that still makes sense when shown at phone-feed size, and you want prompts tuned to each image model's handling of text and composition.

**Category:** Image and video generation studio · **Technique:** One focal subject, squint test, text-safe zone · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini (translation step); GPT Image, Midjourney, FLUX (generation)

## Prerequisites
- The video or article topic and the single idea the viewer should grasp.
- The hook: the curiosity or promise that makes someone click, stated honestly.
- Optional thumbnail text of three words or fewer.
- The channel's colours and any recurring visual elements.
- A way to preview the result at about 160 pixels wide.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{VIDEO_TOPIC}}` | text | yes | What the video is about |
| `{{HOOK}}` | text | yes | The honest reason to click |
| `{{THUMBNAIL_TEXT}}` | text | no | Up to three words, or "none" |
| `{{TARGET_MODELS}}` | list | yes | "GPT Image, Midjourney, FLUX" |
| `{{CHANNEL_STYLE}}` | text | yes | Colours, look, recurring elements |

## The prompt
```xml
<role>
You are a thumbnail designer and prompt engineer for online video. You design images that communicate one idea at very small size, and you write prompts in each image model's native form.
</role>

<objective>
Write one model-native thumbnail prompt per target model that reads clearly at small size. This matters because viewers usually see a thumbnail small and only briefly while scrolling; a busy image is skipped even when the video is good.
</objective>

<audience>
A solo creator who will generate options, preview them small, and add or check the text.
</audience>

<context>
- GPT Image: labelled sections; text in quotes with placement, size and typography.
- Midjourney: prose then parameters (--ar, --stylize, --no, --raw); leave a text-safe zone and add text afterwards.
- FLUX: positive natural-language paragraph, most important content first; describe empty space positively; add text afterwards.
</context>

<inputs>
<video_topic>{{VIDEO_TOPIC}}</video_topic>
<hook>{{HOOK}}</hook>
<thumbnail_text>{{THUMBNAIL_TEXT}}</thumbnail_text>
<target_models>{{TARGET_MODELS}}</target_models>
<channel_style>{{CHANNEL_STYLE}}</channel_style>
</inputs>

<method>
1. First reduce the topic and hook to one focal subject and one visual contrast (before/after, big/small, calm/chaos).
2. Choose a composition: subject large, filling about half the frame; a plain background; a text-safe zone on one side.
3. Then write one prompt per model in its native form.
4. Finally describe a squint test the creator can run.
</method>

<constraints>
- Use one focal subject, because two competing subjects blur into noise at small size.
- Ask for high contrast between subject and background, because low contrast disappears in a feed.
- Keep thumbnail text to three words or fewer and render it only in GPT Image, because short text stays legible and other models may garble letters.
- Keep the image honest to the video content, because a misleading thumbnail loses viewer trust.
- Label numeric parameters as "starting value", because supported values vary by version.
</constraints>

<output_format>
1. "Focal idea" - one sentence.
2. One section per model: complete prompt in a code block, then "Why it differs:" in one sentence.
3. "Squint test" - 3 bullets.
</output_format>

<success_criteria>
Each prompt names one focal subject, a plain high-contrast background and a text-safe zone; only the GPT Image prompt contains quoted text.
</success_criteria>

<if_uncertain>
If the topic has no single visual subject (for example an abstract tutorial), use one bold object that stands for the outcome, and say which object you chose and why.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "one focal subject" | Cluttered scenes that read as noise when small |
| "small size" | Designs judged only at full resolution |
| "high contrast" | Subjects that blend into the background in a feed |
| "three words or fewer" | Sentences that become unreadable smudges |
| "text-safe zone" | No room for the title text added later |
| "honest to the video content" | Clickbait that hurts trust and retention |

## Model tuning
**Translation step.** Claude: it follows the method order literally; keep the focal-idea step first. GPT: low `text.verbosity` keeps the output to prompts plus checks. Gemini: put the composition rules in the system instruction.

**Generation step.** Filled for a fictional channel, **Fixwell Workshop**, video "I repaired a 30-year-old radio with three tools." Text: "3 TOOLS". Style: warm orange and deep navy, close-up hands. 16:9. Values marked "starting value" are suggestions; check the current model version's supported parameters.

- **GPT Image** - labelled sections; the only model asked to render text.
  ```text
  Scene: A bold YouTube-style thumbnail, 16:9, plain deep navy background with a soft warm glow behind the subject.
  Subject: A vintage wooden radio, large, filling the left half of the frame, with its back panel open, and three tools laid in front of it: a screwdriver, pliers and a soldering iron.
  Details: Warm orange rim light on the radio, crisp detail, strong contrast against the navy. On the right third, large heavy sans-serif text "3 TOOLS" in warm orange with a thin dark outline, vertically centred.
  Constraints: Only the text "3 TOOLS", spelled exactly, once. One radio only. Nothing else in the background.
  ```
  Why it differs: GPT Image can render short quoted text with stated placement, so the full thumbnail comes out in one step.
- **Midjourney** - image only, text-safe zone, parameters last.
  ```text
  close-up of a vintage wooden radio with its back panel open, large on the left half of the frame, a screwdriver, pliers and soldering iron laid in front, warm orange rim light, plain deep navy background, strong contrast, crisp detail, empty dark space on the right third --ar 16:9 --stylize 75 --raw --no text, letters, clutter
  ```
  Why it differs: `--ar 16:9` fixes the frame and `--raw` with low `--stylize` (starting value) keeps a clean photographic look; add "3 TOOLS" afterwards in an editor.
- **FLUX** - positive paragraph, subject first, empty space described.
  ```text
  A vintage wooden radio with its back panel open fills the left half of a 16:9 frame, shown close up with crisp detail. In front of it lie three tools: a screwdriver, a pair of pliers and a soldering iron. A warm orange rim light outlines the radio against a plain, smooth deep navy background. The right third of the frame is calm, empty navy space reserved for a title. Strong contrast, simple composition, product-photography clarity.
  ```
  Why it differs: FLUX has no negative prompt, so clutter is avoided by describing a "plain, smooth" background and an "empty" right third.

## Worked example
**Input (filled):** Topic: restoring a 1990s portable radio. Hook: "only three tools needed". Text: "3 TOOLS". Models: GPT Image, Midjourney, FLUX. Style: orange and navy, hands-on.

**Output (abridged):**
Focal idea: an opened vintage radio with exactly three tools, against navy.
GPT Image / Midjourney / FLUX: [prompts as above].
Squint test: shrink to 160 px wide and confirm the radio is identifiable; blur your eyes and confirm the subject still separates from the background; read the text at that size in under one second.

## Pass / fail checks
- **Pass if:** at 160 px wide, the subject is recognisable and the text (if any) is readable.
- **Pass if:** only the GPT Image prompt asks for text.
- **Fail if:** the prompt describes more than one focal subject.
- **Fail if:** the thumbnail promises something the video does not show.

## Variations
- **Face-led:** replace the object with the creator's photo as an input image in GPT Image, asking to change only the background and lighting.
- **Series look:** fix the background colour, rim-light colour and text position across episodes; vary only the subject.

## Safety and limits
Keep thumbnails truthful to the content and avoid using real people's likenesses without consent; platform policies on misleading thumbnails apply to AI-generated images too.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 21/24*
