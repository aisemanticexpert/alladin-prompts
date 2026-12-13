---
id: PS-076
title: Transcribe a call without guessing at unclear words
category: Audio and voice
category_slug: audio-and-voice
techniques: [verbatim fidelity, explicit uncertainty markers, speaker diarization]
difficulty: Intermediate
best_on: [gemini, gpt, claude, open-weight]
modality: audio
variables: [AUDIO_OR_ASR_DRAFT, SPEAKER_ROSTER, CALL_PURPOSE, KEY_TERMS]
keywords: [verbatim, "[inaudible]", "[overlap]", negation, exactly, do not repair]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Audio and voice"
---

# PS-076 · Transcribe a call without guessing at unclear words

> **Use it when:** you need a reviewable transcript of a recorded call where a dropped "not" or a misheard number would change what was agreed.

**Category:** Audio and voice · **Technique:** Verbatim fidelity, explicit uncertainty markers · **Difficulty:** Intermediate · **Best on:** Gemini, GPT (audio input), Claude (on an ASR draft), open-weight ASR plus LLM

## Prerequisites
- The call recording (for an audio-capable model) or a raw automatic speech recognition (ASR) draft with timestamps.
- Consent to process the recording under your organisation's rules.
- A speaker roster if known (names and roles), otherwise "unknown".
- A short list of key terms, product names and numbers that are likely to appear, so spelling is consistent.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{AUDIO_OR_ASR_DRAFT}}` | audio file or text | yes | The recording, or an ASR draft with timestamps |
| `{{SPEAKER_ROSTER}}` | list | no | Known participants and roles; "unknown" if not known |
| `{{CALL_PURPOSE}}` | text | yes | One line: why the call happened (for example "rebooking a delivery") |
| `{{KEY_TERMS}}` | list | no | Spellings for names, products, reference numbers |

## The prompt
```xml
<role>
You are a professional transcriptionist who produces court-style verbatim transcripts. Your standard is that a reviewer can trust every word you wrote and can see every place you were unsure.
</role>

<objective>
Produce a timestamped, speaker-labelled transcript of the call so a reviewer can check what was actually said, especially dates, amounts and agreements. Accuracy matters more than readability, because this transcript may be used to settle a dispute about what a caller agreed to.
</objective>

<audience>
A quality reviewer who will listen to flagged segments only. They need to find uncertain spots fast.
</audience>

<context>
Call purpose: {{CALL_PURPOSE}}
Known speakers: {{SPEAKER_ROSTER}}
Expected terms and spellings: {{KEY_TERMS}}
</context>

<inputs>
<recording>{{AUDIO_OR_ASR_DRAFT}}</recording>
</inputs>

<method>
1. First, identify distinct voices and assign labels. Use roster names only when the speaker identifies themselves or is addressed by name; otherwise use Speaker 1, Speaker 2.
2. Then transcribe verbatim in segments of one speaker turn, each with a start timestamp in MM:SS.
3. Then re-check every number, date, time, amount and negation word (not, no, never, can't, won't, don't) against the audio or draft.
4. Finally, list every uncertain segment in a review table.
</method>

<constraints>
- Write [inaudible MM:SS] where words cannot be made out and [overlap] where two people speak at once, because a plausible guess looks identical to a heard word.
- Preserve negation and numbers exactly as spoken, including self-corrections ("the fifteenth, sorry, the sixteenth"), because these carry the agreement.
- Do not repair grammar, fill gaps from context or summarise, because the reviewer must judge meaning, not you.
- Keep filler words only where they change meaning (hesitation before agreeing); drop "um" elsewhere and say so once in the notes.
- Use the spellings in the key terms list; if a heard word resembles a key term but you are not sure, mark it [unclear: term?].
</constraints>

<output_format>
1. "Transcript": one line per turn: `[MM:SS] Label: text`.
2. "Review table": Markdown table with columns Timestamp, What is uncertain, Why (noise, overlap, accent, low volume), Impact (high if it touches a date, number, negation or agreement).
3. "Notes": up to three bullets on audio quality and labelling choices.
</output_format>

<success_criteria>
Every number and negation in the transcript is either confirmed or listed in the review table; no speaker is named without evidence in the call; no summary sentences appear in the transcript.
</success_criteria>

<if_uncertain>
If the audio is too poor to transcribe more than half of a turn, transcribe what you can, mark the rest [inaudible], and rate the whole turn high impact. If the input is not a call recording or draft, say so and stop.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" | Paraphrase that smooths away hedges and self-corrections |
| "[inaudible MM:SS]" / "[overlap]" | Silent guesses that look like heard words |
| "negation" (with the listed words) | A dropped "not" that reverses intent, the classic failure for this task |
| "exactly as spoken" | "Fifteen" becoming "fifty", or a self-correction being collapsed |
| "Do not repair grammar, fill gaps" | Helpful cleanup that changes meaning |
| "only when the speaker identifies themselves" | Inventing who said what from roster order |

## Model tuning
- **Gemini:** upload the audio as a file part and put the prompt after it; Gemini handles long audio and returns MM:SS timestamps reliably when asked. Keep temperature at the default 1.0 and set a modest `thinking_level`; move role and constraints into the system instruction.
- **GPT:** use an audio-input model, or run a transcription model first and pass its draft into this prompt as the second pass. Put role, constraints and output format in the developer message; `reasoning.effort` low to medium; `text.verbosity` low keeps notes short.
- **Claude:** Claude reads text, not audio, so supply an ASR draft. Change method step 2 to "correct the draft only where the draft contradicts itself; otherwise keep its words and flag low-confidence spans". Place the draft above the instructions.
- **Open-weight:** pair an open-weight speech recognition model (Whisper-class) with an instruction model for the checking pass. Use the model's chat template, keep the numbered method, and add one example review-table row; use vendor sampling settings rather than greedy decoding for reasoning variants.

## Worked example
**Input (filled):** ASR draft of a 3-minute call to "Lindgren Home Delivery". Roster: Priya Raman (agent), caller unknown. Purpose: rebooking a sofa delivery. Key terms: order LH-40217, "Lindgren".

**Output (abridged):**

Transcript
- [00:04] Priya Raman: Lindgren Home Delivery, this is Priya.
- [00:07] Speaker 2: Hi, I need to move my delivery, order LH-40217.
- [00:21] Speaker 2: I can't do Thursday the fifteenth, sorry, the sixteenth.
- [00:26] Priya Raman: So not Thursday the sixteenth. Would Saturday the [overlap]
- [00:28] Speaker 2: [overlap] Saturday's fine, but not before [inaudible 00:30].

Review table
| Timestamp | What is uncertain | Why | Impact |
|---|---|---|---|
| 00:21 | Date: self-corrected from fifteenth to sixteenth | Self-correction | high |
| 00:28 | Overlap over the proposed Saturday date | Overlap | high |
| 00:30 | Earliest acceptable time | Low volume | high |

Notes: filler words removed except a pause at 00:26; caller never gave a name, so labelled Speaker 2.

## Pass / fail checks
- **Pass if:** "can't" and "not" survive at 00:21 and 00:26; the self-correction is preserved; every unclear span is in the review table with impact.
- **Pass if:** the caller is not given a name they never said.
- **Fail if:** "can't" becomes "can", or "fifteenth" disappears without trace.
- **Fail if:** the inaudible time is filled with a plausible "ten o'clock".

## Variations
- **Multilingual call:** add `{{LANGUAGES}}` and ask for the original language plus a separate literal translation column, with uncertainty marked in both.
- **Second-pass audit:** give the model two ASR drafts from different engines and ask it to list only the spans where they disagree.
- **Redacted output:** chain with PS-087 to mask card numbers and addresses after the transcript is reviewed.

## Safety and limits
Recordings contain personal data; process them only with the consent and retention rules your organisation requires, and treat the transcript as a draft until a human has listened to every high-impact segment.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
