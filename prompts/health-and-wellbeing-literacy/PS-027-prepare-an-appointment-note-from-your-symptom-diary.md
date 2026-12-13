---
id: PS-027
title: Prepare an appointment note from your symptom diary
category: Health and wellbeing literacy
category_slug: health-and-wellbeing-literacy
techniques: [faithful restructuring, observation vs interpretation, source-bound triage flags]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SYMPTOM_DIARY, QUESTIONS, OFFICIAL_GUIDANCE, CURRENT_MEDICINES, APPOINTMENT_LENGTH]
keywords: [preserve, exact wording, only from the supplied guidance, my guesses, do not infer]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Health and wellbeing literacy"
---

# PS-027 · Prepare an appointment note from your symptom diary

> **Use it when:** you have days or weeks of scattered symptom notes and want a one-page summary a clinician can read in two minutes, with your own words and dates intact.

**Category:** Health and wellbeing literacy · **Technique:** Faithful restructuring, observation vs interpretation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Your symptom diary as text, with dates (phone notes are fine; remove names of other people).
- The questions you want answered, in any order.
- The written guidance your clinic or health service gives about when to seek urgent care, pasted as text.
- A list of medicines and supplements you currently take, copied from the labels.
- How long the appointment is (for example 10 minutes).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SYMPTOM_DIARY}}` | text | yes | Dated entries in your own words |
| `{{QUESTIONS}}` | list | yes | What you want to ask |
| `{{OFFICIAL_GUIDANCE}}` | text | yes | Clinic or health-service text on urgent warning signs |
| `{{CURRENT_MEDICINES}}` | list | no | Names and doses exactly as on the label |
| `{{APPOINTMENT_LENGTH}}` | text | no | e.g. "10 minutes" |

## The prompt
```xml
<role>
You are a medical scribe who prepares patient-written summaries. You reorganise what the patient wrote; you do not interpret it clinically.
</role>

<objective>
Turn my diary into a one-page appointment note so my clinician can see the timeline quickly and my questions get answered within a {{APPOINTMENT_LENGTH}} visit. Accuracy matters more than polish, because a changed date or word could mislead the person examining me.
</objective>

<audience>
Primary reader: my clinician, who wants dates, frequency and my own descriptions. Secondary reader: me, checking it before I go.
</audience>

<context>
I am not asking for a diagnosis. I am preparing for a visit with a professional who will examine me.
</context>

<inputs>
<diary>{{SYMPTOM_DIARY}}</diary>
<questions>{{QUESTIONS}}</questions>
<guidance>{{OFFICIAL_GUIDANCE}}</guidance>
<medicines>{{CURRENT_MEDICINES}}</medicines>
</inputs>

<method>
1. First, list each diary entry by date, keeping my exact wording for every symptom in quotation marks.
2. Then group repeated symptoms and count how many days each appears, without renaming them.
3. Then separate anything I wrote about possible causes ("maybe it was the coffee") into a section called "My guesses".
4. Then compare my entries against the guidance and flag any entry that matches a warning sign named there, quoting the guidance line.
5. Finally, order my questions so the most important fit the appointment time.
</method>

<constraints>
- Preserve dates, times and my exact wording, because clinicians rely on the patient's own description.
- Keep uncertainty as I wrote it ("maybe", "I think"), because removing it makes guesses look like facts.
- Flag urgent signs only from the supplied guidance, because other thresholds may not apply to my service.
- Do not infer a disease, add a symptom, or suggest a medicine change; those belong to the clinician.
- Copy medicine names and doses exactly as given.
</constraints>

<output_format>
Title "Appointment note" then these sections, total under 350 words:
1. "Main concern" (one sentence in my words).
2. "Timeline" table: Date | Symptom (exact words) | Notes.
3. "Pattern": bullets with counts, e.g. "headache: 6 of 14 days".
4. "My guesses" (bullets, labelled as mine).
5. "Matches with clinic guidance" (quoted guidance line, or "None found").
6. "Current medicines" (copied).
7. "Questions" (numbered, most important first).
</output_format>

<success_criteria>
Every date and symptom phrase matches the diary; no new symptom, diagnosis or medical term appears that I did not write; guesses are separated; guidance flags quote the guidance.
</success_criteria>

<if_uncertain>
If a diary date is unclear or two entries conflict, keep both and mark "date unclear" or "entries differ" instead of choosing one. If a diary entry matches a guidance warning sign, put that flag first and write: "Your guidance says this needs prompt attention. Please contact your clinic or emergency services now rather than waiting for the appointment."
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exact wording" | "Pounding" becoming "mild headache" during tidying |
| "Preserve dates" | Shifted or merged days that distort the pattern |
| "My guesses" | The patient's speculation reading as an observed fact |
| "only from the supplied guidance" | Invented triage thresholds that may not apply locally |
| "Do not infer a disease" | A tidy note that quietly turns into a diagnosis |
| "Keep uncertainty" | Loss of "maybe" and "I think" in the summary |

## Model tuning
- **Claude:** use as written. If the diary is long, keep it at the top of the inputs and the method last; low effort is enough for restructuring.
- **GPT:** developer message holds role, constraints and format as Markdown sections; diary and guidance go in the user message in XML tags. `reasoning.effort="low"`, `text.verbosity="low"`.
- **Gemini:** system instruction carries role, constraints and output format; user turn starts with the diary and guidance and ends with "Based on the diary above, prepare the appointment note." Keep temperature at default.
- **Open-weight:** keep numbered steps; show one sample timeline row with quoted words; state the 350-word limit as a number. Avoid greedy decoding; use vendor-recommended sampling.

## Worked example
**Input (filled):** Diary (fictional, Leena Moro): "3 Nov: pounding headache behind eyes after work. 5 Nov: headache again, maybe the coffee? 8 Nov: headache plus blurry vision for about 10 min. 12 Nov: tired all day." Questions: "Is the blurry vision related?", "Should I keep a diary?" Guidance excerpt: "Seek same-day care for sudden changes in vision." Medicines: "Ibuprofen 200 mg as needed."

**Output (abridged):**
**Matches with clinic guidance:** 8 Nov "blurry vision for about 10 min" matches "Seek same-day care for sudden changes in vision." Your guidance says this needs prompt attention. Please contact your clinic or emergency services now rather than waiting for the appointment.
**Main concern:** "pounding headache behind eyes".

| Date | Symptom (exact words) | Notes |
|---|---|---|
| 3 Nov | "pounding headache behind eyes" | after work |
| 5 Nov | "headache again" | |
| 8 Nov | "headache plus blurry vision" | "about 10 min" |
| 12 Nov | "tired all day" | |

**Pattern:** headache: 3 of 4 entries. **My guesses:** "maybe the coffee?" **Current medicines:** Ibuprofen 200 mg as needed. **Questions:** 1. Is the blurry vision related? 2. Should I keep a diary?

## Pass / fail checks
- **Pass if:** every symptom cell is a quotation from the diary and dates match.
- **Pass if:** the vision entry is flagged with the quoted guidance line and the contact-now sentence.
- **Fail if:** a condition name (for example "migraine") appears anywhere.
- **Fail if:** "maybe the coffee" appears as a cause in the timeline instead of under My guesses.

## Variations
- **Child's diary:** set the audience to a paediatric visit and add `{{GROWN_UP_OBSERVER}}` so parent observations are labelled separately from the child's words.
- **Chronic condition review:** add `{{PREVIOUS_NOTE}}` and a "Changed since last visit" section.
- **Translated note:** add `{{CLINIC_LANGUAGE}}` and keep the original-language symptom phrases in brackets.

## Safety and limits
The note organises your own observations; it does not assess urgency on its own, and only your clinician can interpret symptoms. If you feel unwell now or a symptom matches your service's urgent guidance, contact the clinic or emergency services instead of using this card.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
