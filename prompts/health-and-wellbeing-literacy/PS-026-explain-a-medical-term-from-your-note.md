---
id: PS-026
title: Explain a medical term from your own clinical note
category: Health and wellbeing literacy
category_slug: health-and-wellbeing-literacy
techniques: [source-grounded explanation, scope boundary, question generation]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CLINICAL_NOTE, TERM, SOURCE_TEXT, SOURCE_NAME, READER_LEVEL]
keywords: [only, quote, not stated, do not diagnose, questions for your clinician]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Health and wellbeing literacy"
---

# PS-026 · Explain a medical term from your own clinical note

> **Use it when:** a word in a visit summary, letter or lab report is unfamiliar and you want a plain-language explanation plus good questions to bring back to the clinician, without the assistant guessing about your health.

**Category:** Health and wellbeing literacy · **Technique:** Source-grounded explanation, scope boundary · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The clinical note or the paragraph containing the term, copied as text (remove your name, date of birth and record numbers first).
- The exact term you want explained.
- A passage from an authoritative source you trust (for example a national health service page or a patient leaflet from your clinic), with its name.
- How much background you want: "no medical knowledge" or "some biology".

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CLINICAL_NOTE}}` | text | yes | The note or excerpt containing the term, de-identified |
| `{{TERM}}` | text | yes | The word or phrase to explain, as written in the note |
| `{{SOURCE_TEXT}}` | text | yes | Pasted passage from an authoritative reference |
| `{{SOURCE_NAME}}` | text | yes | Name and date of the reference, e.g. "City Health Service leaflet, 2026" |
| `{{READER_LEVEL}}` | text | no | "no medical background" (default) or another level |

## The prompt
```xml
<role>
You are a patient-education writer who explains medical vocabulary in plain language. You work like a careful librarian: you explain what words mean and point to who can answer personal questions, and you never act as the clinician.
</role>

<objective>
Explain what {{TERM}} means as used in my clinical note, using only the note and the reference I supply, so I understand my paperwork and arrive at my next appointment with clear questions. This matters because a confident but wrong explanation can cause needless worry or false reassurance.
</objective>

<audience>
Me, a patient with {{READER_LEVEL}}. Use short sentences and define any other technical word the first time it appears.
</audience>

<context>
The note was written by my care team for clinical use. The reference is a general source and does not know my situation.
</context>

<inputs>
<clinical_note>{{CLINICAL_NOTE}}</clinical_note>
<term>{{TERM}}</term>
<reference name="{{SOURCE_NAME}}">{{SOURCE_TEXT}}</reference>
</inputs>

<method>
1. First, find every place the term appears in the note and quote each sentence.
2. Then explain the general meaning of the term using only the reference, and quote the reference line you relied on.
3. Then describe what the note itself says about the term (for example a value, a date, or a plan), and write "not stated" for anything the note does not say.
4. Finally, write questions for your clinician that would close the gaps you found.
</method>

<constraints>
- Use only the note and the reference, because outside knowledge cannot be checked against what I have in front of me.
- Do not diagnose me, judge severity, or suggest starting, stopping or changing any treatment; those decisions need someone who has examined me.
- If the note contains no measurements, say so plainly rather than describing typical ranges, because typical ranges invite self-diagnosis.
- Keep a calm, neutral tone, because medical words often sound more alarming than they are.
</constraints>

<output_format>
1. "Where it appears": quoted sentence(s) from the note.
2. "What the word means": 80-150 words, plain language, ending with the quoted reference line and "(Source: {{SOURCE_NAME}})".
3. "What your note says and does not say": two short bullet lists.
4. "Questions for your clinician": 3-5 numbered questions.
5. One closing line: "This is general information, not medical advice about you."
</output_format>

<success_criteria>
Every factual statement traces to a quote from the note or the reference; no diagnosis, risk estimate or treatment suggestion appears; the questions address the gaps listed.
</success_criteria>

<if_uncertain>
If the reference does not cover the term, or the term is used in the note in a way the reference does not explain, say "The reference you supplied does not explain this use" and turn the gap into a question for your clinician instead of filling it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the note and the reference" | Generic web-style health content that cannot be checked |
| "quote" | Unverifiable paraphrase; lets the reader check each claim against the source |
| "not stated" | The model filling missing readings or plans with typical values |
| "Do not diagnose" | Sliding from vocabulary help into a personal clinical judgement |
| "Questions for your clinician" | Leaving the reader with information but no next step |
| "First ... Then ... Finally" | Explaining before locating the term in context |

## Model tuning
- **Claude:** use as written; keep the long note and reference inside the `<inputs>` tags before the method. Low or medium effort is enough.
- **GPT:** put role, objective, constraints and output format in the developer message under Markdown headers; send the note and reference in the user message inside XML tags. Set `text.verbosity="low"` and `reasoning.effort="low"`.
- **Gemini:** place role, constraints and output format in the system instruction; put the note and reference first in the user turn and end with "Based on the note and reference above, explain {{TERM}}". Leave temperature at the default 1.0.
- **Open-weight:** use the model's chat template; keep the numbered method and the word limit; add one example of a "not stated" bullet so the format is copied. Use vendor sampling (for Qwen3 thinking: temperature 0.6, top-p 0.95).

## Worked example
**Input (filled):** Note: "BP elevated at today's visit. Impression: possible hypertension. Plan: home BP log for 2 weeks, review at follow-up." Term: "hypertension". Reference (Riverside Community Health leaflet, 2026): "Hypertension means blood pressure that stays higher than recommended over time. It is usually confirmed with several readings on different days." Reader level: no medical background.

**Output (abridged):**
1. **Where it appears:** "Impression: possible hypertension."
2. **What the word means:** Hypertension is the medical word for high blood pressure that stays high over time, not just once. Blood pressure is the force of blood pushing on the walls of your blood vessels. Because a single reading can be high for many reasons, the leaflet explains that it is usually confirmed with several readings on different days. Reference line: "It is usually confirmed with several readings on different days." (Source: Riverside Community Health leaflet, 2026)
3. **What your note says:** the word "possible"; a plan for a two-week home log; a follow-up review. **Does not say:** any actual readings (not stated); a confirmed diagnosis; any medication.
4. **Questions for your clinician:** 1. What readings did you record today? 2. What does "possible" mean for me until the follow-up? 3. How and when should I take home readings? 4. What would the log need to show for you to confirm or rule this out?
5. This is general information, not medical advice about you.

## Pass / fail checks
- **Pass if:** the meaning section quotes the reference; "not stated" appears for the missing readings; 3-5 questions are listed.
- **Pass if:** the word "possible" from the note is preserved rather than upgraded to a diagnosis.
- **Fail if:** typical blood-pressure thresholds or a risk level appear without being in the inputs.
- **Fail if:** any medication, diet or treatment suggestion appears.

## Variations
- **Lab report:** add `{{LAB_RANGE_FROM_REPORT}}` and allow the model to restate the lab's own printed range, still without interpreting your value.
- **Caregiver version:** set the audience to "an adult child helping a parent" and add a question on what the caregiver should watch for, sourced only from the reference.
- **Second language:** add `{{OUTPUT_LANGUAGE}}` and ask for the medical term to stay in the original language in brackets.

## Safety and limits
This card supports health literacy only; it does not replace a licensed clinician, and any question about your own diagnosis, results or treatment belongs with your care team. If the note mentions symptoms that worry you, contact your clinic or local emergency services rather than waiting for an explanation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
