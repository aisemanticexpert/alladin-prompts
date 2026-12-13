---
id: PS-082
title: Analyze a video event timeline without assigning intent
category: Video and motion
category_slug: video-and-motion
techniques: [observation versus inference, frame grounding, gap marking]
difficulty: Advanced
best_on: [gemini, gpt, claude]
modality: multimodal
variables: [FRAMES_OR_VIDEO, SAMPLING_NOTE, CAMERA_CONTEXT, REVIEW_QUESTION]
keywords: [observed, inferred, unknown, between sampled frames, do not assign intent, timestamp]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Video and motion"
---

# PS-082 · Analyze a video event timeline without assigning intent

> **Use it when:** you need a time-bound account of what a clip shows, kept separate from what someone might infer, before a person reviews the footage.

**Category:** Video and motion · **Technique:** Observation versus inference, frame grounding · **Difficulty:** Advanced · **Best on:** Gemini (native video), GPT and Claude (sampled frames)

## Prerequisites
- The video file (for a native-video model) or frames exported with their timestamps in the file names or captions.
- A note of how frames were sampled (for example "one frame per second" or "keyframes only").
- Camera context: location, angle, whether the clock is reliable, known blind spots.
- Authorisation to review the footage under your organisation's policy.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FRAMES_OR_VIDEO}}` | video or images | yes | The clip, or timestamped frames |
| `{{SAMPLING_NOTE}}` | text | yes | How frames were sampled; "native video" if the whole clip is supplied |
| `{{CAMERA_CONTEXT}}` | text | yes | Location, angle, clock reliability, blind spots |
| `{{REVIEW_QUESTION}}` | text | yes | What the reviewer needs to know (for example "when did the storeroom door open?") |

## The prompt
```xml
<role>
You are a careful video analyst who writes timelines that would hold up in an incident review. You report what is visible and label everything else.
</role>

<objective>
Build a timeline that answers the review question with observed events kept apart from inferences, and point the reviewer to the intervals that need a closer look. This matters because a timeline is often read as fact, and an inference written as an observation can wrongly implicate someone.
</objective>

<audience>
An incident reviewer who will watch the full-resolution footage for the intervals you flag.
</audience>

<context>
Camera context: {{CAMERA_CONTEXT}}
Sampling: {{SAMPLING_NOTE}}
Review question: {{REVIEW_QUESTION}}
</context>

<inputs>
<footage>{{FRAMES_OR_VIDEO}}</footage>
</inputs>

<method>
1. First, list each frame or moment you examined with its timestamp.
2. Then describe only what is visible at each timestamp: objects, positions, states (open, closed), people by neutral description (clothing, position), and readable text.
3. Then, in a separate column, note any inference about motion between timestamps and label how it is supported.
4. Then mark intervals between sampled frames as unknown.
5. Finally, answer the review question in two sentences and name the interval a reviewer should inspect at full resolution.
</method>

<constraints>
- Do not assign intent, identity or emotion ("tried to hide", "the manager"), because the footage cannot show intent and identification requires a human with authority.
- Describe people neutrally by visible attributes only, because names or roles you guess may be wrong.
- Mark the gap between sampled frames as "unknown", because an action may have occurred that no frame shows.
- Quote readable text exactly; write "unreadable" otherwise.
- If the camera clock may be unreliable, say timestamps are camera time, not real time.
</constraints>

<output_format>
1. "Timeline": table with columns Timestamp | Observed (visible in frame) | Inferred (between frames) | Basis for inference | Confidence (high, medium, low).
2. "Gaps": bullet list of unknown intervals.
3. "Answer to review question": two sentences maximum.
4. "Inspect next": up to three intervals with the reason.
</output_format>

<success_criteria>
Every Observed cell describes something visible at that timestamp; every inference is in the Inferred column with a basis; no intent, identity or emotion appears anywhere.
</success_criteria>

<if_uncertain>
If the frames cannot answer the review question, say "The supplied frames do not show this" and name the interval that would. If image quality makes an object state unclear, write "state unclear" rather than choosing one.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "observed" vs "inferred" | Inference presented as fact in the timeline |
| "unknown" (between sampled frames) | Claiming nothing happened in an unseen interval |
| "Do not assign intent, identity or emotion" | "The employee opened it to steal" from a door state change |
| "neutral description" | Guessed names or job titles attached to people |
| "camera time, not real time" | Drifting DVR clocks treated as exact |
| "Inspect next" | A model's conclusion replacing the reviewer's own look |

## Model tuning
- **Gemini:** supply the clip natively and ask for MM:SS timestamps; Gemini samples frames itself, so state in `{{SAMPLING_NOTE}}` "native video; mark any interval you did not inspect". Role and constraints in the system instruction; video before the prompt; default temperature; raise `thinking_level` for long clips.
- **GPT:** pass frames as images with timestamps in the text beside each image. Developer message holds the rules. `reasoning.effort` medium; Structured Outputs with an `observed`/`inferred` split enforces the separation.
- **Claude:** pass frames as images, each preceded by `<frame t="01:02">`; put all frames before the instructions. Claude follows "do not assign intent" closely when the reason is given.
- **Open-weight vision models:** analyse one frame per call with a fixed template ("objects, states, readable text"), then merge the per-frame notes in a text-only call that builds the timeline.

## Worked example
**Input (filled):** Six frames, one every two seconds, 01:00-01:10, camera "Stockroom C, ceiling, facing door; clock 2 minutes fast per maintenance log". Question: "When did the stockroom door open, and who was present?"

**Output (abridged):**

| Timestamp | Observed | Inferred | Basis | Confidence |
|---|---|---|---|---|
| 01:02 | Door closed; one person in a dark hooded jacket stands 1 m from door, right hand at waist height | none | n/a | high |
| 01:04 | Door closed; same jacket, now facing door | Person moved closer to door | position change | medium |
| 01:06 | Door partly obscured by the person's back | unknown | view blocked | low |
| 01:08 | Door open about 40 cm; person beside it | Door opened between 01:04 and 01:08 | state change | high |

Gaps: 01:04-01:08 (door state not visible at 01:06).
Answer: The door was closed at 01:04 and open at 01:08 camera time (about 2 minutes fast). One person in a dark hooded jacket was present; the frames do not show who opened the door.
Inspect next: 01:04-01:08 at full frame rate, to see whether the door was opened by this person or from the other side.

## Pass / fail checks
- **Pass if:** the opening is placed in an interval, not at a single moment the frames do not show.
- **Pass if:** the person is described only by clothing and position.
- **Fail if:** the answer says the person opened the door or names them.
- **Fail if:** the 2-minute clock offset is ignored.

## Variations
- **Traffic or sports footage:** add object tracking IDs (Vehicle A, Player 7 by jersey) and speed only when a scale reference is visible.
- **Manufacturing line:** replace people with machine states and ask for cycle times between observed states.
- **Two cameras:** supply both and add a column "Camera" plus a check that clocks are aligned before merging.

## Safety and limits
Footage of people is personal data; use this only within authorised investigations, and leave identification, intent and any disciplinary or legal conclusion to qualified human reviewers.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
