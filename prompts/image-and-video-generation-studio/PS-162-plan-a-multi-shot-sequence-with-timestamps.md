---
id: PS-162
title: Plan a multi-shot sequence with timestamps and continuity
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [shot list, continuity sheet, timestamped beats, clip-per-shot, sequential phrasing]
difficulty: Advanced
best_on: [claude, gpt, gemini, veo, sora, runway]
modality: video
variables: [SEQUENCE_BRIEF, CONTINUITY_ANCHORS, TOTAL_DURATION, TARGET_MODELS, SHOT_COUNT]
keywords: [continuity block, timestamped beats, one clip per shot, then, verbatim, match on]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-162 · Plan a multi-shot sequence with timestamps and continuity

> **Use it when:** you need a short sequence of several shots (a 15-30 second spot or story beat) and want the same characters, wardrobe, light and props to hold from shot to shot in each video model's native format.

**Category:** Image and video generation studio · **Technique:** Shot list, continuity sheet, timestamped beats · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (translation step); Veo, Sora, Runway (generation)

## Prerequisites
- A sequence brief: story, setting, mood, ending.
- Continuity anchors: character look, wardrobe, props, time of day, light direction, palette.
- Total duration and the number of shots you can afford to generate.
- Knowledge of each model's maximum clip length and multi-shot support in your current version.
- An editor (any video editing tool) to assemble clips.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SEQUENCE_BRIEF}}` | text | yes | Story, setting, mood, ending |
| `{{CONTINUITY_ANCHORS}}` | list | yes | Elements that must match across shots |
| `{{TOTAL_DURATION}}` | text | yes | For example "16 seconds" |
| `{{TARGET_MODELS}}` | list | yes | "Veo, Sora, Runway" |
| `{{SHOT_COUNT}}` | number | yes | Number of shots, for example 4 |

## The prompt
```xml
<role>
You are a director and continuity supervisor who plans short multi-shot sequences for video models and writes each model's prompts in its native form.
</role>

<objective>
Turn the sequence brief into a timed shot list, a continuity block, and model-native prompts: timestamped beats for Veo, one short clip prompt per shot for Sora, and sequential "X, then Y" prompts for Runway. This matters because characters, clothes and light drift between separately generated shots, and a sequence with mismatched shots looks broken even when each clip looks good alone.
</objective>

<audience>
A small production team who will generate the clips, assemble them in an editor and check continuity.
</audience>

<context>
- Veo: [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]; multi-shot sequences can be written as timestamped beats, for example "[00:00-00:04]"; sound on "SFX:" and "Ambient noise:" lines.
- Sora: brief like a cinematographer; one camera move and one subject action per shot; keep each clip short and assemble them; duration and size are API parameters; name 3-5 palette colours.
- Runway: "[camera] shot of [subject] [action] in [environment]"; positive phrasing; sequential action inside one clip as "X, then Y".
</context>

<inputs>
<sequence_brief>{{SEQUENCE_BRIEF}}</sequence_brief>
<continuity_anchors>{{CONTINUITY_ANCHORS}}</continuity_anchors>
<total_duration>{{TOTAL_DURATION}}</total_duration>
<target_models>{{TARGET_MODELS}}</target_models>
<shot_count>{{SHOT_COUNT}}</shot_count>
</inputs>

<method>
1. First write a continuity block of 40 to 70 words covering character, wardrobe, props, location, time of day, light direction and palette.
2. Divide the total duration into the requested number of shots, each with timing, framing, one camera move, one action and the cut point ("match on" an action or a look).
3. Then write the Veo prompt as one block of timestamped beats; the Sora prompts as one prompt per shot; the Runway prompts as one per shot using "then" for a two-step action.
4. Finally write a continuity checklist for assembly.
</method>

<constraints>
- Repeat the continuity block verbatim in every Sora and Runway prompt and once at the top of the Veo prompt, because rephrasing invites changes in wardrobe and light.
- Give each shot one camera move and one action, because extra motion in short clips becomes unreadable.
- Keep light direction and time of day fixed unless the story changes them, because light jumps are the most visible continuity break.
- Plan each cut on a matching action or look, because matched cuts hide small differences between clips.
- Make timestamps add up exactly to the total duration, because the beats double as the edit plan.
- Label numeric settings as "starting value", because maximum clip lengths and sizes vary by version.
</constraints>

<output_format>
1. "Continuity block" in a code block.
2. "Shot list" - table: Shot | Time | Framing | Camera move | Action | Cut on.
3. "Veo" - one code block with timestamped beats and sound lines; "Why it differs:" one sentence.
4. "Sora" - one code block per shot plus a "Settings:" line; "Why it differs:" one sentence.
5. "Runway" - one code block per shot; "Why it differs:" one sentence.
6. "Continuity checklist" - 5 bullets.
</output_format>

<success_criteria>
Timestamps sum to the total duration; the continuity block text is identical wherever it appears; every shot has one camera move and one action; each model's section uses its native structure.
</success_criteria>

<if_uncertain>
If the total duration exceeds what one Veo generation can cover in your version, split the beats across two generations at a matched cut and say where.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "continuity block" / "verbatim" | Wardrobe, prop and light drift between clips |
| "timestamped beats" | A Veo sequence with no timing control |
| "one prompt per shot" (Sora) | Overloaded clips trying to hold a whole sequence |
| "then" (Runway) | Two actions happening at once instead of in order |
| "match on" | Hard cuts that expose small differences |
| "add up exactly" | Beats that do not fit the edit |

## Model tuning
**Translation step.** Claude: the shot list table is followed literally; keep its columns. GPT: Structured Outputs can return the shot list as JSON for an edit decision list. Gemini: put the model rules in the system instruction and the brief last.

**Generation step.** Filled for a fictional bakery, **Hearthstone Bakery**, 16-second spot "First loaf of the morning", 4 shots, 16:9. Continuity block (used below): "Hearthstone Bakery before dawn: a small stone-walled kitchen lit by warm tungsten pendant lamps and the orange glow of a wood-fired oven on the left. Baker Ines, fifties, grey hair in a low bun, navy apron over a cream shirt, flour on her forearms. Palette: amber, flour white, charcoal stone, navy." Values marked "starting value" are suggestions; check the current model version's supported parameters and clip lengths.

- **Veo** - one generation, timestamped beats.
  ```text
  Hearthstone Bakery before dawn: a small stone-walled kitchen lit by warm tungsten pendant lamps and the orange glow of a wood-fired oven on the left. Baker Ines, fifties, grey hair in a low bun, navy apron over a cream shirt, flour on her forearms. Palette: amber, flour white, charcoal stone, navy.
  [00:00-00:04] Wide shot, static. Ines dusts flour across the wooden worktable; it drifts through the lamplight.
  [00:04-00:08] Close-up, slow push-in. Her hands shape a round loaf and score it with one quick cut.
  [00:08-00:12] Medium shot from the oven side, static. Ines slides the loaf into the glowing oven on a long wooden peel.
  [00:12-00:16] Close-up, slow pull-back. She lifts the finished golden loaf out and breathes in; a small smile.
  SFX: soft thump of dough, a scrape of the peel, a crackle as the crust cools.
  Ambient noise: low fire crackle and a quiet early-morning hush.
  ```
  Why it differs: Veo can take the whole sequence as timestamped beats under one shared description, with sound on labelled lines.
- **Sora** - one short clip per shot; shot 2 shown, the others follow the same pattern.
  ```text
  Hearthstone Bakery before dawn: a small stone-walled kitchen lit by warm tungsten pendant lamps and the orange glow of a wood-fired oven on the left. Baker Ines, fifties, grey hair in a low bun, navy apron over a cream shirt, flour on her forearms. Palette: amber, flour white, charcoal stone, navy.
  Shot 2 of 4.
  Camera: Close-up on the worktable, slow push-in. One move only.
  Action: Ines's hands shape a round loaf and score the top with one quick cut.
  Continuity: Lamplight from above and oven glow from the left, as in shot 1. Cut out on the scoring motion.
  ```
  Settings: per clip `size: 1280x720`, `seconds: 4` (starting values; use the durations your Sora version accepts), then assemble in an editor.
  Why it differs: Sora works best with one shot per clip and takes length as a parameter, so the sequence is built in the edit.
- **Runway** - one prompt per shot; "then" for ordered action. Shot 3 shown.
  ```text
  Medium static shot of a baker in a navy apron sliding a round loaf into a glowing wood-fired oven on a long wooden peel, then drawing the empty peel back out, in a small stone-walled bakery kitchen before dawn. Hearthstone Bakery before dawn: a small stone-walled kitchen lit by warm tungsten pendant lamps and the orange glow of a wood-fired oven on the left. Baker Ines, fifties, grey hair in a low bun, navy apron over a cream shirt, flour on her forearms. Palette: amber, flour white, charcoal stone, navy.
  ```
  Why it differs: Runway reads the camera-subject-action-environment sentence first and orders two actions with "then"; the continuity block follows it unchanged.

## Worked example
**Input (filled):** Brief: "The quiet ritual of the first loaf; ends on the baker's small smile." Anchors: as in the continuity block. Duration: 16 seconds. Models: Veo, Sora, Runway. Shots: 4.

**Output (abridged):**
Shot list:
| Shot | Time | Framing | Camera move | Action | Cut on |
|---|---|---|---|---|---|
| 1 | 0-4 s | Wide | Static | Flour dusted on table | Flour settling |
| 2 | 4-8 s | Close-up | Push-in | Shape and score loaf | Scoring motion |
| 3 | 8-12 s | Medium | Static | Loaf into oven | Peel withdrawn |
| 4 | 12-16 s | Close-up | Pull-back | Lift loaf, smile | End |
Continuity checklist: apron navy in all shots; bun and flour on forearms consistent; oven glow always from the left; same lamp warmth; loaf shape matches from shot 2 to shot 4.

## Pass / fail checks
- **Pass if:** beat timings sum to 16 seconds.
- **Pass if:** the continuity block is identical in every Sora and Runway prompt.
- **Fail if:** a shot has two camera moves or the light direction changes without a story reason.
- **Fail if:** Runway prompts list simultaneous actions without "then".

## Variations
- **Start from stills:** generate a key frame for each shot as an image first, then animate each with PS-161 for tighter continuity.
- **Dialogue sequence:** combine with PS-160, one speaker per shot, and cut on the end of each line.

## Safety and limits
Use fictional people or consenting performers, and label assembled AI-generated sequences according to your platform's rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
