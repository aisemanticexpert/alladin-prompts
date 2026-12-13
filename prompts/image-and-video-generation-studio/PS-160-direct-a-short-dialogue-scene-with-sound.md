---
id: PS-160
title: Direct a short dialogue scene with sound
category: Image and video generation studio
category_slug: image-and-video-generation-studio
techniques: [quoted dialogue, labelled sound lines, speaker attribution, line budget per clip]
difficulty: Advanced
best_on: [claude, gpt, gemini, veo, sora]
modality: video
variables: [SCENE_BRIEF, CHARACTERS, DIALOGUE_DRAFT, TARGET_MODELS, CLIP_LENGTH]
keywords: [in quotes, speaker, SFX:, Ambient noise:, Dialogue, short lines, one camera move]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image and video generation studio"
---

# PS-160 · Direct a short dialogue scene with sound

> **Use it when:** you want a short generated clip in which characters speak specific lines, with sound effects and ambience, and need the scene written in Veo's and Sora's native formats.

**Category:** Image and video generation studio · **Technique:** Quoted dialogue, labelled sound lines, speaker attribution · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini (translation step); Veo, Sora (generation)

## Prerequisites
- A scene brief: place, time, situation, mood.
- Character descriptions (fictional), with distinguishing clothing and voice notes.
- A dialogue draft, ideally already short.
- The clip length and format your model version supports, and whether that version generates audio.
- A plan to check lip sync and pronunciation, and to re-record or caption if needed.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SCENE_BRIEF}}` | text | yes | Setting, situation, mood |
| `{{CHARACTERS}}` | list | yes | Name, look, voice for each speaker |
| `{{DIALOGUE_DRAFT}}` | text | yes | The lines as written |
| `{{TARGET_MODELS}}` | list | yes | "Veo, Sora" |
| `{{CLIP_LENGTH}}` | text | yes | For example "8 seconds, 16:9" |

## The prompt
```xml
<role>
You are a film director, dialogue editor and prompt engineer who writes short spoken scenes for video models with audio.
</role>

<objective>
Turn the scene brief and dialogue draft into one complete, model-native prompt per target model, with every spoken line attributed and quoted and sound written on its own lines. This matters because unattributed or overlong dialogue makes the wrong character speak, rushes the lines or cuts them off, and sound mixed into the visual description is often ignored.
</objective>

<audience>
A short-film maker who will generate takes, check lip sync and sound, and choose the best take.
</audience>

<context>
- Veo: [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]; spoken lines in quotes with who says them; sound on separate "SFX:" and "Ambient noise:" lines.
- Sora: brief like a cinematographer; one camera move and one subject action per shot; a labelled Dialogue block with speaker names; duration and size are API parameters.
</context>

<inputs>
<scene_brief>{{SCENE_BRIEF}}</scene_brief>
<characters>{{CHARACTERS}}</characters>
<dialogue_draft>{{DIALOGUE_DRAFT}}</dialogue_draft>
<target_models>{{TARGET_MODELS}}</target_models>
<clip_length>{{CLIP_LENGTH}}</clip_length>
</inputs>

<method>
1. First fit the dialogue to the clip: assume roughly two to three spoken words per second plus pauses (a starting assumption to adjust after the first take), and trim to the essential lines.
2. Assign each line to one named speaker with a visible cue (clothing, position) so the model knows who speaks.
3. Then write one prompt per model in its native format, with sound effects and ambience on their own lines.
4. Finally list what to check in each take.
</method>

<constraints>
- Put every spoken line in quotes with its speaker, because unattributed lines are given to the wrong character.
- Keep lines short and few enough for the clip length, because overlong dialogue is rushed or cut off.
- Keep one camera move and simple actions, because complex motion during speech harms lip sync.
- Write sound on labelled lines, because sound buried in visual description is easy for the model to drop.
- Preserve the meaning of the draft when trimming and show every change, because the writer must approve edits to their lines.
- Label numeric settings as "starting value", because accepted lengths and sizes vary by version.
</constraints>

<output_format>
1. "Trimmed dialogue" - each line with speaker, and a "Changed:" note for any edit.
2. One section per model: complete prompt in a code block, "Settings:" line, then "Why it differs:" in one sentence.
3. "Check each take" - 4 bullets.
</output_format>

<success_criteria>
Every line is quoted and attributed; total words fit the stated pace for the clip length; sound appears on labelled lines; each prompt has a single camera move.
</success_criteria>

<if_uncertain>
If the dialogue cannot fit the clip without losing meaning, split it into two clips with a matching camera position and say where the split falls.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "in quotes with its speaker" | Lines spoken by the wrong character |
| "short and few enough for the clip length" | Rushed or truncated speech |
| "SFX:" / "Ambient noise:" | Sound ignored when mixed into visual prose |
| "Dialogue block" (Sora) | Lines scattered through the description without attribution |
| "one camera move" | Busy motion that breaks lip sync |
| "show every change" | Silent rewrites of the writer's lines |

## Model tuning
**Translation step.** Claude: put the dialogue draft in its tag and ask for the "Changed:" notes; it will not silently rewrite. GPT: a moderate `reasoning.effort` helps with the word-count fitting. Gemini: give the pace rule in the system instruction and the draft last.

**Generation step.** Filled for a fictional scene: a late-night ferry deck. Characters: **Mara**, forties, yellow raincoat, calm low voice; **Teo**, twenties, grey hoodie, nervous quick voice. Draft trimmed to two lines. 8 seconds, 16:9. Values marked "starting value" are suggestions; check the current model version's supported parameters and audio support.

- **Veo** - quoted lines with speaker, sound lines separate.
  ```text
  Medium two-shot at eye level, slow push-in. On the rain-wet deck of a small ferry at night, Mara, a woman in her forties in a yellow raincoat, leans on the railing beside Teo, a young man in a grey hoodie who grips a paper cup. Teo turns to her and says nervously, "Do you think they'll still be waiting?" Mara keeps her eyes on the dark water and answers calmly, "They waited ten years. One more night won't matter." Harbour lights shimmer on the black water behind them; cinematic, cool blue night grade with warm deck lamps.
  SFX: a ferry horn sounds once in the distance after Mara speaks.
  Ambient noise: steady engine rumble, light rain on the deck, waves against the hull.
  ```
  Settings: set length and aspect in the tool; confirm audio generation is on for your Veo version.
  Why it differs: Veo reads dialogue as quoted speech inside the action and sound from labelled `SFX:` and `Ambient noise:` lines.
- **Sora** - cinematographer brief with a Dialogue block.
  ```text
  A quiet late-night moment on the open deck of a small ferry, rain-wet boards, harbour lights behind.
  Camera: Medium two-shot at eye level, slow push-in. One move only.
  Characters: Mara, forties, yellow raincoat, leaning on the railing, calm low voice. Teo, twenties, grey hoodie, holding a paper cup, quick nervous voice.
  Actions: Teo turns toward Mara as he speaks; Mara keeps looking at the water as she answers.
  Dialogue:
  - Teo: "Do you think they'll still be waiting?"
  - Mara: "They waited ten years. One more night won't matter."
  Sound: distant ferry horn once after Mara's line; engine rumble, light rain, waves on the hull.
  Palette: navy, black water, warm amber deck lamps, wet grey steel.
  ```
  Settings: `size: 1280x720`, `seconds: 8` (starting values; use what your Sora version accepts).
  Why it differs: Sora takes a labelled Dialogue block with speaker names, and clip length and size go in API parameters.

## Worked example
**Input (filled):** Scene: two strangers on a night ferry heading to a family reunion. Characters: Mara, Teo (as above). Draft: Teo: "Do you honestly think after all this time they're still going to be there waiting for us?" Mara: "They waited ten years for us to come home. One more night won't matter to them." Models: Veo, Sora. Clip: 8 seconds, 16:9.

**Output (abridged):**
Trimmed dialogue: Teo: "Do you think they'll still be waiting?" Changed: shortened from 18 to 7 words. Mara: "They waited ten years. One more night won't matter." Changed: removed "for us to come home" and "to them". Total 16 words, about 6 seconds of speech with pauses.
Veo / Sora: [prompts as above].
Check each take: right speaker's lips move for each line; no words cut off; horn falls after Mara's line; voices match the character notes.

## Pass / fail checks
- **Pass if:** both lines are quoted and attributed in each prompt.
- **Pass if:** total dialogue fits the pace rule for 8 seconds.
- **Fail if:** sound is described only inside the visual paragraph.
- **Fail if:** trimmed lines change meaning without a "Changed:" note.

## Variations
- **Voice-over:** replace on-screen dialogue with a narrator line labelled as voice-over and keep characters silent to avoid lip-sync issues.
- **Longer exchange:** split into shot-reverse-shot clips with PS-162, one speaker per clip.

## Safety and limits
Use fictional characters or people who have consented; do not generate speech that imitates a real person's voice or puts words in a real person's mouth.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
