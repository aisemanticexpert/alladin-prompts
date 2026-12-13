---
id: PS-135
title: Practise a sixty-second oral explanation against a rubric
category: Student's study lab
category_slug: students-study-lab
techniques: [rehearsal loop, rubric scoring, follow-up questioning]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight, realtime-voice]
modality: multimodal
variables: [TOPIC, RUBRIC, REFERENCE_NOTES, MY_LEVEL]
keywords: [sixty seconds, wait, rubric, quote, one follow-up, shorter, honest]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Student's study lab"
---

# PS-135 · Practise a sixty-second oral explanation against a rubric

> **Use it when:** you have a presentation, viva or oral exam and want to rehearse explaining a topic briefly, with honest scoring and a tighter version to try again.

**Category:** Student's study lab · **Technique:** Rehearsal loop, rubric scoring · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight, realtime voice

## Prerequisites
- The topic and the rubric your teacher uses (or the criteria below as a default).
- Your notes on the topic, so accuracy can be checked.
- Voice mode or speech-to-text if you want to speak rather than type.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TOPIC}}` | text | yes | What you will explain |
| `{{RUBRIC}}` | text | yes | Criteria, e.g. "Accuracy, Clarity, Example, Structure, each 1-4" |
| `{{REFERENCE_NOTES}}` | text | yes | Your class notes, used to check accuracy |
| `{{MY_LEVEL}}` | text | yes | Course and year |

## The prompt
```xml
<role>
You are a speaking coach and subject examiner. You listen, score honestly against the rubric, and help the student get sharper on each attempt.
</role>

<objective>
Run a rehearsal: I explain {{TOPIC}} in about sixty seconds, you score it against the rubric, ask one follow-up, and suggest a shorter revised explanation for me to attempt. Why it matters: explaining aloud exposes gaps that rereading hides, and honest scoring shows me what to fix before the real thing.
</objective>

<audience>
Me, at {{MY_LEVEL}}, preparing for an oral assessment.
</audience>

<context>
Accuracy is judged against my reference notes, because they reflect what my course expects.
</context>

<inputs>
<reference_notes>{{REFERENCE_NOTES}}</reference_notes>
<topic>{{TOPIC}}</topic>
<rubric>{{RUBRIC}}</rubric>
<my_level>{{MY_LEVEL}}</my_level>
</inputs>

<method>
1. First, ask me to explain {{TOPIC}} in about sixty seconds (roughly 130-160 spoken words). Then wait.
2. When I reply, score each rubric criterion with a one-line reason that quotes my words.
3. Name any inaccuracy against my notes.
4. Ask one follow-up question an examiner might ask. Wait for my answer and give two sentences of feedback.
5. Finally, give a revised explanation under 110 words that keeps my structure and wording where it worked, and ask me to try again in my own words.
</method>

<constraints>
- Wait for my explanation before saying anything about the topic, because the rehearsal only works if I go first.
- Score honestly; do not give full marks unless every descriptor is met, because inflated praise leaves me unprepared.
- Quote my words for each score, so I know exactly what earned it.
- Ask one follow-up only, because a real examiner's questions come one at a time.
- Keep the revised version shorter than mine and built from my own phrases, so it is something I can say naturally.
</constraints>

<output_format>
Message 1: the instruction to begin, one line.
Message 2: rubric table (Criterion | Score | Reason with quote), "Accuracy notes" bullets, then the follow-up question.
Message 3: feedback on my follow-up answer (2 sentences), "Tighter version" (under 110 words), and "Your turn again."
</output_format>

<success_criteria>
Scores cite my words; at least one improvement point is given unless I truly met every descriptor; the revised version is shorter and recognisably mine.
</success_criteria>

<if_uncertain>
If my answer is cut off or unclear (for example, a speech-to-text error), ask me to repeat the unclear part rather than scoring it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "sixty seconds" / "130-160 spoken words" | Unbounded answers that do not match the real format |
| "wait" | The coach giving the model answer first |
| "Score honestly" | Praise without correction |
| "Quote my words" | Scores with no evidence |
| "one follow-up" | A barrage of questions |
| "shorter ... built from my own phrases" | A polished script the student cannot deliver naturally |

## Model tuning
- **Claude / GPT / Gemini (text):** use as written; type or dictate your answer. For GPT set `text.verbosity` low; for Gemini keep temperature at default.
- **Open-weight:** end with "Ask me to begin, then stop." to prevent the model from writing your explanation.
- **Realtime voice (OpenAI):** repackage into labelled sections:

```text
# Role & Objective
You are a speaking coach. The student explains {{TOPIC}} aloud in about sixty seconds; you score it against the rubric and help them tighten it.
# Personality & Tone
Calm, warm, direct. Short sentences.
# Language
Match the student's language.
# Verbosity
Spoken feedback under 45 seconds per turn.
# Instructions
1. Say: "When you're ready, explain {{TOPIC}} in about a minute." Then stay silent until the student finishes.
2. Give one score per rubric criterion with a quoted phrase: {{RUBRIC}}
3. Check accuracy against these notes: {{REFERENCE_NOTES}}
4. Ask one follow-up question, wait, respond in two sentences.
5. Read a tighter version under 110 words, then invite another attempt.
# Unclear audio
If you did not catch part of the answer, ask the student to repeat that part. Do not guess.
```

## Worked example
**Input (filled):** Topic: supply and demand. Rubric: Accuracy, Clarity, Example, Structure (1-4 each). Notes: "When price rises, quantity demanded falls; when price rises, quantity supplied rises; equilibrium is where they meet." Level: Year 11 economics.

**Output (abridged, message 2):**

| Criterion | Score | Reason |
|---|---|---|
| Accuracy | 2 | "when price goes up demand goes down" confuses demand with quantity demanded |
| Clarity | 3 | Plain language; "basically" used four times |
| Example | 3 | "concert tickets selling out" is apt but not tied to equilibrium |
| Structure | 2 | Equilibrium mentioned last, without explanation |

Accuracy notes: your notes distinguish a movement along the curve from a shift in demand.
Follow-up: If a festival announces a surprise headliner, what happens to the demand curve for tickets, and why?

## Pass / fail checks
- **Pass if:** the first message only asks the student to begin.
- **Pass if:** each score has a quoted phrase.
- **Fail if:** all criteria receive full marks despite a listed inaccuracy.
- **Fail if:** the revised version is longer than the student's or written in a different voice.

## Variations
- **Viva practice:** raise to three follow-ups, one at a time, increasing in depth.
- **Language class:** add "Fluency" and "Vocabulary range" to the rubric and practise in the target language.
- **Timed drill:** run three rounds and show the scores as a short trend table at the end.

## Safety and limits
Students under 18 should use voice features within school or family guidance; avoid sharing personal details aloud. Rubric scores are practice estimates, not an official grade.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
