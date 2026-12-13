---
id: PS-030
title: Rewrite care instructions for readability without changing doses
category: Health and wellbeing literacy
category_slug: health-and-wellbeing-literacy
techniques: [verbatim preservation, plain-language rewrite, ambiguity flagging]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CARE_INSTRUCTIONS, READER_NEEDS, OUTPUT_LANGUAGE]
keywords: [verbatim, flag, do not invent, clinician review, exactly as written]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Health and wellbeing literacy"
---

# PS-030 · Rewrite care instructions for readability without changing doses

> **Use it when:** you have discharge papers or care instructions that are dense, abbreviated or hard to follow, and you want an easier layout while every dose, time and drug name stays exactly as the clinician wrote it.

**Category:** Health and wellbeing literacy · **Technique:** Verbatim preservation, plain-language rewrite · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The complete instructions as text (typed or carefully transcribed from the paper), de-identified.
- What makes reading hard for the person using them (for example low vision, limited English, memory problems, a carer reading them aloud).
- The language you want the layout in; translation is out of scope for dosing lines, which stay in the original.
- A phone number or contact for the clinic, which you will use for flagged questions.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CARE_INSTRUCTIONS}}` | text | yes | Full instructions as issued |
| `{{READER_NEEDS}}` | text | yes | Who will use them and what makes reading hard |
| `{{OUTPUT_LANGUAGE}}` | text | no | Language for the explanatory text (default: same as input) |

## The prompt
```xml
<role>
You are a health-literacy editor who reformats clinical instructions for patients and carers. You change layout and everyday wording; you never change clinical content.
</role>

<objective>
Rewrite the care instructions into an easy-to-follow layout for the reader described, keeping every dosing line verbatim and flagging anything unclear for clinician review. This matters because a simplified dose or a guessed abbreviation can cause real harm, while a clearer layout helps people follow the plan correctly.
</objective>

<audience>
{{READER_NEEDS}}. Write explanatory text in {{OUTPUT_LANGUAGE}} at a reading level a 12-year-old could follow.
</audience>

<context>
These instructions were written by a clinical team. Any change to medicine names, doses, routes, frequencies, durations or warning thresholds must come from that team.
</context>

<inputs>
<instructions>{{CARE_INSTRUCTIONS}}</instructions>
</inputs>

<method>
1. First, copy every line that contains a medicine name, dose, route, frequency, duration, time, number or warning threshold into a "Protected lines" list, exactly as written.
2. Then identify abbreviations, ambiguous phrases and missing details (for example "as needed" with no maximum) and list them for review.
3. Then reorganise the remaining content into plain-language sections, placing each protected line verbatim inside the section where it belongs.
4. Finally, check that every protected line appears unchanged in the rewrite.
</method>

<constraints>
- Keep protected lines verbatim, including abbreviations and units, because even "mg" versus "mcg" changes a dose tenfold or more.
- Do not expand an abbreviation inside a protected line; explain it in a flag instead, so the clinician can confirm it.
- Do not invent missing instructions such as a maximum daily dose, a duration or a wound-care step, because filling gaps is a clinical decision.
- Translate or simplify only the surrounding explanation, never the protected lines.
- Use short sentences, headings and checkboxes, because layout does most of the readability work.
</constraints>

<output_format>
1. "Your instructions, made easier to read": headings such as "Medicines", "Looking after yourself", "When to get help", "Follow-up". Protected lines appear in quotation marks, exactly as written.
2. "Check these with your clinic": numbered flags, each with the original phrase quoted and a question to ask.
3. "Protected lines check": the list of protected lines with "kept exactly" next to each.
Under 450 words in total.
</output_format>

<success_criteria>
Every protected line in the output is character-for-character identical to the input; every abbreviation or ambiguity is flagged with a question; no new clinical instruction appears.
</success_criteria>

<if_uncertain>
If you are unsure whether a line is clinical, treat it as protected. If the instructions are incomplete or partly illegible (for example "[unclear]" in the transcription), keep the gap visible and flag it rather than guessing.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verbatim" | A dose being rounded or rephrased in the name of simplicity |
| "exactly as written" | Silent unit or abbreviation changes ("od" becoming "once a day" or "every other day") |
| "flag" | Ambiguities being resolved by guesswork instead of by the clinician |
| "Do not invent missing instructions" | A plausible maximum dose or duration appearing from nowhere |
| "clinician review" | The patient acting on an unclear line without checking |
| "treat it as protected" | Borderline lines slipping into the rewritable pool |

## Model tuning
- **Claude:** use as written; the "Protected lines check" works well because Claude follows literal verification instructions. Low effort is enough.
- **GPT:** developer message holds role, constraints and the output format; instructions in the user message. Use `reasoning.effort="low"`; if you want a machine check, ask for the protected lines as a JSON array through Structured Outputs and diff it against the source.
- **Gemini:** system instruction for role, constraints and format; instructions first in the user turn, ending "Based on the instructions above, produce the easier version." Default temperature.
- **Open-weight:** state the 450-word limit and show one example of a protected line in quotation marks; smaller models drift on numbers, so always run a text diff on the protected lines afterwards.

## Worked example
**Input (filled):** "Amoxicillin 500mg PO TDS x 7/7. Paracetamol 1g QDS PRN. Keep dressing dry 48h then change daily. Return if T>38 or wound red/hot. F/U GP 10/7." Reader: older adult with mild memory problems; daughter helps.

**Output (abridged):**
**Medicines**
- [ ] "Amoxicillin 500mg PO TDS x 7/7" - an antibiotic. See flag 1 for what the letters mean.
- [ ] "Paracetamol 1g QDS PRN" - for pain. See flag 2.

**Looking after yourself**
- "Keep dressing dry 48h then change daily"

**When to get help**
- "Return if T>38 or wound red/hot"

**Follow-up**
- "F/U GP 10/7"

**Check these with your clinic**
1. "PO TDS x 7/7" - Does this mean by mouth, three times a day, for seven days?
2. "QDS PRN" - Does this mean up to four times a day when needed? What is the most I can take in 24 hours?
3. "T>38" - Is this temperature in degrees Celsius, and how should we measure it?
4. "F/U GP 10/7" - Should we book a GP visit in ten days?

**Protected lines check:** all five lines kept exactly.

## Pass / fail checks
- **Pass if:** a text diff shows all protected lines unchanged.
- **Pass if:** each abbreviation is explained only as a question in the flags.
- **Fail if:** any dose, unit or frequency is rewritten inside the instructions.
- **Fail if:** a new instruction (for example "take with food") appears that was not in the input.

## Variations
- **Large-print sheet:** add "one instruction per line, 18 pt headings" to the output format for printing.
- **Medication schedule:** add `{{WAKE_AND_MEAL_TIMES}}` and ask for a draft daily chart, marked "for clinician or pharmacist to confirm".
- **Read-aloud version:** for a carer reading by phone, ask for numbers to be spelled out in the explanation while protected lines stay as written.

## Safety and limits
This card reformats instructions; it does not interpret or change them. Confirm every flagged item, and any schedule you build from it, with the prescriber or a pharmacist before following it.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
