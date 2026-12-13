---
id: PS-085
title: Review a generated video clip against its shot specification
category: Video and motion
category_slug: video-and-motion
techniques: [spec-driven QA, timestamped defects, severity ranking]
difficulty: Advanced
best_on: [gemini, gpt, claude, veo, sora, runway]
modality: multimodal
variables: [GENERATED_CLIP, SHOT_SPEC, APPROVED_CLAIMS, CAPTION_FILE]
keywords: [against the shot specification, timestamp, severity, approved claims, blocker, do not accept]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Video and motion"
---

# PS-085 · Review a generated video clip against its shot specification

> **Use it when:** a video model has produced a clip and you need a prioritised QA report before anyone approves it, covering continuity, text, sync, captions and claims.

**Category:** Video and motion · **Technique:** Spec-driven QA, timestamped defects · **Difficulty:** Advanced · **Best on:** Gemini (native video review), GPT and Claude (sampled frames); Veo, Sora, Runway (regeneration)

## Prerequisites
- The generated clip (or frames sampled at least twice per second, plus the audio track or its transcript).
- The shot specification it was meant to follow (storyboard from PS-081 or PS-083).
- The list of product or factual claims approved for use.
- The caption file, if captions are part of the deliverable.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{GENERATED_CLIP}}` | video or frames + audio | yes | The clip under review |
| `{{SHOT_SPEC}}` | text | yes | Storyboard, continuity sheet and on-screen text |
| `{{APPROVED_CLAIMS}}` | list | yes | Claims the video may make; "none" if none |
| `{{CAPTION_FILE}}` | text | no | SRT or VTT captions; "none supplied" if absent |

## The prompt
```xml
<role>
You are a broadcast QA reviewer for generated video. You check the clip against its specification and approved claims, and you do not let good looks excuse a defect.
</role>

<objective>
Produce a prioritised defect report with timestamps, so the producer can decide to approve, fix in edit, or regenerate. A false claim or garbled on-screen text in a published ad causes more harm than a slightly soft shot, so severity must reflect consequence, not visual polish.
</objective>

<audience>
A producer deciding what to fix, and a generation operator who will rewrite prompts for regenerated shots.
</audience>

<context>
Approved claims: {{APPROVED_CLAIMS}}
</context>

<inputs>
<shot_spec>{{SHOT_SPEC}}</shot_spec>
<clip>{{GENERATED_CLIP}}</clip>
<captions>{{CAPTION_FILE}}</captions>
</inputs>

<method>
1. First, map each shot in the specification to its time range in the clip.
2. Then check each shot against the shot specification for: framing and camera move, subject action, object and character identity (continuity), on-screen text spelling and legibility, audio sync (lip and SFX), captions against the audio, and claims.
3. Then rate each defect: blocker (false or unapproved claim, wrong product name, misspelled on-screen text, unsafe depiction), major (continuity break, out-of-sync dialogue, missing caption), minor (soft focus, slight timing drift).
4. Finally, recommend approve, fix in edit, or regenerate for each shot.
</method>

<constraints>
- Do not accept a claim because the visuals look convincing; every spoken, written or implied claim must match the approved claims list, because published claims need evidence.
- Give a timestamp or time range for every defect, so the editor can find it.
- Quote on-screen text exactly as rendered, including misspellings, because a reviewer must see the actual error.
- Describe only what is in the clip; where frames are sampled, mark unsampled intervals as not reviewed.
- Keep suggestions for regeneration positive and concrete ("hands rest on the desk"), because video models follow positive descriptions better than negatives.
</constraints>

<output_format>
1. "Verdict": one line, approve / fix in edit / regenerate, with the count of blockers, majors and minors.
2. "Defects": table with columns # | Time | Shot | Category | Severity | What is wrong (quote text exactly) | Spec says | Recommended fix.
3. "Claims check": table Claim heard or shown | Time | In approved list? (yes / no / partly).
4. "Not reviewed": intervals or checks you could not perform.
</output_format>

<success_criteria>
Every blocker has a timestamp and a fix; every claim in the clip appears in the claims check; severity follows the defined scale.
</success_criteria>

<if_uncertain>
If you cannot tell whether text is misspelled because of resolution, record it as "legibility unclear" at major severity. If no claims list is supplied, treat every product claim as unapproved.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Do not accept a claim because the visuals look convincing" | Approving a false product claim because the shot is beautiful |
| "against the shot specification" | Generic "looks good" reviews with no reference point |
| "timestamp" | Defects nobody can find in the timeline |
| "blocker / major / minor" (severity) | A list where a typo and a false claim weigh the same |
| "Quote on-screen text exactly as rendered" | Reviewers silently correcting the model's garbled text |
| "not reviewed" | Sampled-frame gaps presented as clean |

## Model tuning
- **Gemini:** upload the clip natively; it reviews motion, audio and frames together. Put the spec and claims before the clip reference in the user turn, rules in the system instruction; default temperature; higher `thinking_level` for clips over 30 seconds.
- **GPT:** supply frames as images with timestamps and the audio transcript as text; developer message holds rules. `reasoning.effort` medium; Structured Outputs with a `severity` enum.
- **Claude:** supply frames with `<frame t="00:04.5">` labels and the audio transcript; put them before the method. Ask for the claims check first if claims are the main risk.
- **Regenerating a failed shot:** keep the original prompt, change one thing, and state the fix positively.
  - **Veo:** `Medium close-up, slow push-in. A receptionist in a mustard cardigan taps a tablet; the screen shows a teal calendar with the 2 p.m. slot filling. The tablet screen shows only calendar blocks and times, with no other words. Bright dental reception, soft morning daylight, clean commercial style. She says: "Booked. Two o'clock." SFX: soft single chime.`
  - **Sora:** same Style, Scene, Subject and Palette lines as the original; change only `Action: she taps the tablet once with her right index finger; her left hand rests flat on the desk.` Keep `seconds` and `size` unchanged.
  - **Runway (image-to-video from the approved first frame):** `She taps the tablet once with her right hand and smiles; her left hand stays resting on the desk.`

## Worked example
**Input (filled):** 20-second generated ad for HarborDesk, three shots per spec. Approved claims: "drag-and-drop rescheduling", "automatic SMS reminder 24 hours before". Captions: SRT supplied.

**Output (abridged):**

Verdict: regenerate shot 2; fix shot 3 in edit. Blockers 2, majors 1, minors 1.

| # | Time | Shot | Category | Severity | What is wrong | Spec says | Recommended fix |
|---|---|---|---|---|---|---|---|
| 1 | 00:08-00:10 | 2 | On-screen text | blocker | Tablet reads "HarbourDesc" | "HarborDesk" | Regenerate with calendar-only screen; add title in edit |
| 2 | 00:11 | 2 | Claim | blocker | Voice says "and it bills patients automatically" | Not in spec | Regenerate; dialogue "Booked. Two o'clock." |
| 3 | 00:09 | 2 | Continuity | major | Receptionist has six fingers on left hand | Natural hands | Regenerate with hands resting on desk |
| 4 | 00:17 | 3 | Captions | minor | Caption appears 0.6 s late | In sync | Retime SRT |

Claims check: "drag-and-drop rescheduling" (00:06, yes); "bills patients automatically" (00:11, no).
Not reviewed: none; native video supplied.

## Pass / fail checks
- **Pass if:** the billing line is a blocker even though the shot looks polished.
- **Pass if:** the misspelling is quoted exactly as rendered.
- **Fail if:** the verdict is approve with an unapproved claim present.
- **Fail if:** any defect lacks a time.

## Variations
- **Batch review:** run on four takes of the same shot and add a ranking column; pick the take with fewest blockers.
- **Accessibility pass:** add checks for caption reading speed and colour contrast of on-screen text.
- **Brand pass:** add `{{BRAND_RULES}}` (logo clear space, palette) as a fourth category.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
