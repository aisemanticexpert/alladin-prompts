---
id: PS-079
title: Prepare a podcast edit list from a timed transcript
category: Audio and voice
category_slug: audio-and-voice
techniques: [timecode grounding, verbatim clip selection, review flags]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TIMED_TRANSCRIPT, EPISODE_GOAL, SHOW_FORMAT, CLIP_COUNT]
keywords: [verbatim, exact start and end, audio review, only, candidate, chapter]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Audio and voice"
---

# PS-079 · Prepare a podcast edit list from a timed transcript

> **Use it when:** you have a long interview transcript with timecodes and want chapters, titles and social clips you can cut straight away without inventing quotes.

**Category:** Audio and voice · **Technique:** Timecode grounding, verbatim clip selection · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A transcript with timecodes at least every turn (HH:MM:SS), ideally speaker-labelled.
- The episode's goal or angle in one sentence.
- Show format notes: typical episode length, chapter style, clip length limits for your platforms.
- Guest approval status for any clips (some guests review quotes before publication).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TIMED_TRANSCRIPT}}` | text | yes | Transcript with HH:MM:SS timecodes |
| `{{EPISODE_GOAL}}` | text | yes | What the episode should leave listeners with |
| `{{SHOW_FORMAT}}` | text | yes | Chapter style, clip length limits, tone |
| `{{CLIP_COUNT}}` | number | yes | How many social clips to propose |

## The prompt
```xml
<role>
You are a podcast producer who prepares edit decision lists for an audio editor. You work from the transcript and timecodes, and you never put words in a guest's mouth.
</role>

<objective>
Propose chapter boundaries, episode title options and short clips with exact timecodes, so the editor can cut the episode in one session. Accuracy matters because a misquoted clip posted publicly damages trust with the guest.
</objective>

<audience>
An audio editor who will jump to each timecode in their editing software, and a host who approves titles.
</audience>

<context>
Episode goal: {{EPISODE_GOAL}}
Show format: {{SHOW_FORMAT}}
</context>

<inputs>
<transcript>{{TIMED_TRANSCRIPT}}</transcript>
<clip_count>{{CLIP_COUNT}}</clip_count>
</inputs>

<method>
1. First, read the full transcript and note topic shifts with their timecodes.
2. Then propose chapters at natural topic shifts, starting each at the first word of the new topic.
3. Then choose {{CLIP_COUNT}} candidate clips that stand alone without the question, serve the episode goal, and fit the length limit.
4. Then draft three title options grounded in what was actually said.
5. Finally, mark any clip where the transcript looks unreliable (garbled words, [inaudible], crosstalk) for audio review.
</method>

<constraints>
- Quote clip text verbatim from the transcript, because the clip will be cut from the audio and must match what listeners hear.
- Give exact start and end timecodes for every chapter and clip; estimate an end only within the turn, and mark it "end approx." when the transcript lacks a closing timecode.
- Use only the transcript; do not add facts about the guest or topic, because titles built on outside facts may be wrong.
- Keep each clip's meaning intact: start and end at sentence boundaries, and do not drop a qualifying clause ("in our small pilot") that changes the claim.
- Titles must not promise content that is not in the episode.
</constraints>

<output_format>
1. "Chapters": table with columns Start | End | Chapter title (max 6 words).
2. "Clips": table with columns # | Start | End | Length (s) | Verbatim quote | Why it works | Review flag.
3. "Title options": three numbered lines, each under 70 characters, with the timecode of the moment it draws on.
4. "Editor notes": up to three bullets (crosstalk, long pauses, sections that could be trimmed).
</output_format>

<success_criteria>
Every quote appears word for word in the transcript at the stated timecode; every clip fits the length limit; chapters cover the episode without gaps or overlaps.
</success_criteria>

<if_uncertain>
If fewer than {{CLIP_COUNT}} moments stand alone, propose fewer and say why. If timecodes are missing for a section, list that section in Editor notes instead of guessing times.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" | Tidied-up "sound bites" the guest never said |
| "exact start and end timecodes" | Vague "around the middle" pointers that waste editing time |
| "audio review" | Garbled transcript spans being published as quotes |
| "Use only the transcript" | Titles that borrow facts from the guest's public profile |
| "do not drop a qualifying clause" | A cautious claim clipped into a sweeping one |
| "candidate clips" / "stand alone" | Clips that make no sense without the host's question |

## Model tuning
- **Claude:** place the full transcript at the top and the instructions after it; Claude's long-context recall makes verbatim quoting reliable. Ask it to list quotes in a scratch section first if quotes drift.
- **GPT:** developer message holds role, method and output format; transcript in the user message. `reasoning.effort` medium; Structured Outputs with `clips[]` (start, end, quote) let a script validate quotes against the transcript.
- **Gemini:** transcript first, then "Based on the transcript above, prepare the edit list"; one example clip row formatted exactly like the output. Gemini can also take the audio itself if you want it to confirm review flags; keep temperature at default.
- **Open-weight:** chunk long transcripts into 10-minute segments, run steps 1-3 per chunk, then a final merge call for chapters and titles; give a numeric clip length ("30 to 60 seconds").

## Worked example
**Input (filled):** 41-minute interview, "Field Notes" podcast, host Dana Whitfield, guest Arjun Mehta (orchard owner) on switching to drip irrigation. Goal: practical lessons for small growers. Format: chapters 4-8; clips 30-60 seconds. Clip count: 3.

**Output (abridged):**

Chapters
| Start | End | Chapter title |
|---|---|---|
| 00:00:00 | 00:03:40 | Welcome and the dry year |
| 00:03:41 | 00:14:12 | Choosing a drip system |
| 00:14:13 | 00:27:55 | What went wrong first season |

Clips
| # | Start | End | Length (s) | Verbatim quote | Why it works | Review flag |
|---|---|---|---|---|---|---|
| 1 | 00:15:02 | 00:15:48 | 46 | "We buried the lines too shallow, and the first frost split half of them. In our small orchard that was a week of repairs." | Concrete mistake, keeps the "small orchard" qualifier | none |
| 2 | 00:22:10 | 00:22:51 | 41 | "Check your filter every [inaudible] or you're watering mud." | Practical tip | audio review: interval word inaudible |

Title options
1. "We buried the lines too shallow": a drip irrigation first year (00:15:02)

Editor notes: 00:31:20 to 00:33:05 is crosstalk; candidate trim.

## Pass / fail checks
- **Pass if:** quotes match the transcript word for word, including the qualifier.
- **Pass if:** the clip with [inaudible] carries an audio review flag rather than a filled-in word.
- **Fail if:** a quote appears that is not in the transcript.
- **Fail if:** chapters overlap or skip time.

## Variations
- **Video podcast:** add a column for camera angle and a "visual hook" note for vertical clips.
- **Show notes:** add a section of five bullet takeaways, each with a timecode.
- **Guest approval pack:** output only the clips table plus a polite request for approval, for sending to the guest.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
