---
id: PS-039
title: Translate an accessibility request with a back-translation check
category: Travel and local planning
category_slug: travel-and-local-planning
techniques: [requirement-preserving translation, back-translation, confirmation question]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [REQUEST_TEXT, TARGET_LANGUAGE, REGISTER, BOOKING_DETAILS]
keywords: [preserve, exactly, back-translation, ask them to confirm, do not soften]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Travel and local planning"
---

# PS-039 · Translate an accessibility request with a back-translation check

> **Use it when:** you need to send a hotel or host a request for specific accessibility features in a language you do not read, and you want to be sure the requirements survive translation.

**Category:** Travel and local planning · **Technique:** Requirement-preserving translation, back-translation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Your request written in your own language, with each requirement stated concretely (for example "roll-in shower with no lip", "no steps between entrance and room", "door at least 80 cm wide").
- The language (and country, if usage differs) of the recipient.
- The tone needed (formal email, short chat message).
- Booking details to include (dates, booking reference), with no payment information.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{REQUEST_TEXT}}` | text | yes | Your message, with each requirement explicit |
| `{{TARGET_LANGUAGE}}` | text | yes | Language and country, e.g. "Portuguese (Portugal)" |
| `{{REGISTER}}` | text | yes | "formal email" or "short message" |
| `{{BOOKING_DETAILS}}` | text | no | Dates and booking reference |

## The prompt
```xml
<role>
You are a professional translator experienced in travel and accessibility vocabulary. You translate requirements precisely and keep the recipient's likely terminology in mind.
</role>

<objective>
Translate my accessibility request into {{TARGET_LANGUAGE}} in a {{REGISTER}} register, preserving every requirement exactly, and provide a back-translation so I can check nothing changed. This matters because "accessible" means different things to different hotels, and a softened requirement can leave a guest unable to use the room.
</objective>

<audience>
Recipient: reception or host staff who read {{TARGET_LANGUAGE}}. Checker: me, reading the back-translation in my own language.
</audience>

<inputs>
<request>{{REQUEST_TEXT}}</request>
<booking>{{BOOKING_DETAILS}}</booking>
</inputs>

<method>
1. First, list each requirement in my request as a numbered item, in my words.
2. Then translate the full message, using the most specific standard term for each feature in {{TARGET_LANGUAGE}}.
3. Then add a closing question asking the recipient to confirm each numbered requirement individually.
4. Then back-translate your translation literally into the language of my request.
5. Finally, compare the back-translation against my list and note any requirement that changed, was weakened, or has no exact equivalent.
</method>

<constraints>
- Preserve each requirement exactly, including measurements and words such as "no" and "any", because small shifts ("few steps" for "no steps") change suitability.
- Do not soften requirements into preferences ("if possible"), because the recipient may then treat them as optional.
- Do not add promises that the hotel can provide the features; the message asks them to confirm.
- Keep numbering in the translation so the recipient can answer point by point.
- Leave booking references and dates exactly as given.
</constraints>

<output_format>
1. "Requirements": numbered list in my language.
2. "Message in {{TARGET_LANGUAGE}}": ready to send.
3. "Back-translation": literal, line by line.
4. "Check": table with columns Requirement | Kept exactly? (yes / changed) | Note.
</output_format>

<success_criteria>
Every requirement appears, numbered, in the translation; the back-translation matches the meaning of each requirement; the message asks for confirmation rather than assuming availability.
</success_criteria>

<if_uncertain>
If a feature has no exact equivalent term, keep a short description instead of a near-synonym and flag it in the Check table. If you are not confident in regional usage, say so in a Note and suggest the recipient reply with photos or measurements.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "preserving every requirement exactly" | "No steps" becoming "few steps" |
| "back-translation" | Unchecked translation the sender cannot read |
| "confirm each numbered requirement" | Vague "yes, we are accessible" replies |
| "Do not soften" | Requirements turned into polite optional wishes |
| "Do not add promises" | A message implying the hotel already agreed |
| "no exact equivalent" | Near-synonyms silently replacing technical terms |

## Model tuning
- **Claude:** use as written. Claude's literal reading suits the requirement list; low effort is fine.
- **GPT:** developer message for role, constraints and format; request in the user turn. `reasoning.effort="low"`; ask for the Check table via Structured Outputs if you automate it.
- **Gemini:** system instruction for constraints and format; request first, then "Based on the request above, translate and back-translate it." Default temperature.
- **Open-weight:** quality varies by language; prefer a model with documented strength in the target language, and run the back-translation in a separate call or a different model for an independent check.

## Worked example
**Input (filled):** Request: "Hello, I have booked a room from 3 to 6 May 2027, reference QH-7781. I use a wheelchair. I need: 1. a roll-in shower with no lip, 2. no steps between the entrance and the room, 3. a bed no higher than 50 cm. Please confirm." Target: Spanish (Spain). Register: formal email.

**Output (abridged):**
**Message in Spanish (Spain):** "Buenos días: Tengo una reserva del 3 al 6 de mayo de 2027, referencia QH-7781. Uso silla de ruedas y necesito: 1. una ducha a ras de suelo, sin ningún escalón ni reborde; 2. ningún escalón entre la entrada y la habitación; 3. una cama de una altura máxima de 50 cm. ¿Podrían confirmar cada uno de estos tres puntos por separado? Muchas gracias."
**Back-translation:** "Good morning: I have a booking from 3 to 6 May 2027, reference QH-7781. I use a wheelchair and I need: 1. a floor-level shower, without any step or lip; 2. no step between the entrance and the room; 3. a bed with a maximum height of 50 cm. Could you confirm each of these three points separately? Thank you very much."

| Requirement | Kept exactly? | Note |
|---|---|---|
| 1. Roll-in shower, no lip | yes | "a ras de suelo" is the common term; "sin ningún reborde" keeps "no lip" |
| 2. No steps entrance to room | yes | |
| 3. Bed no higher than 50 cm | yes | |

## Pass / fail checks
- **Pass if:** all three requirements are numbered in the translation and the back-translation.
- **Pass if:** the message asks for confirmation of each point.
- **Fail if:** "si es posible" or similar softening appears.
- **Fail if:** the measurement changes or is dropped.

## Variations
- **Dietary or medical needs:** replace accessibility items with allergens and add "cross-contamination" as an explicit requirement.
- **Phone card:** produce a short version to show staff on a phone screen, large text, numbered.
- **Reply check:** paste the hotel's reply and ask for a translation and a point-by-point answered/unanswered table.

## Safety and limits
Translation quality varies by language; have a fluent speaker check critical requests where possible, and treat the hotel's written point-by-point reply, not this translation, as the confirmation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
