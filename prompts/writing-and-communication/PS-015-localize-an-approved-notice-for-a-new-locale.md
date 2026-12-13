---
id: PS-015
title: Localize an approved notice and queue items for native review
category: Writing and communication
category_slug: writing-and-communication
techniques: [localization, protected terms, review queue]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCE_NOTICE, TARGET_LOCALE, PROTECTED_TERMS, AUDIENCE, DATE_FORMAT]
keywords: [preserve exactly, protected, unambiguous date, native reviewer, flag, do not claim]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Writing and communication"
---

# PS-015 · Localize an approved notice and queue items for native review

> **Use it when:** an approved announcement must be adapted for readers in another language or region, with legal names, dates, money and contact details kept exactly, and anything uncertain sent to a native reviewer.

**Category:** Writing and communication · **Technique:** Localization, protected terms, review queue · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved source notice.
- The target locale (language plus region, for example "Spanish, Mexico").
- A list of protected terms that must stay unchanged: legal entity names, product names, contact details, reference numbers.
- The preferred date format for the target locale, or permission to spell months out.
- A named native-speaker reviewer who will check the draft.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_NOTICE}}` | text | yes | The approved notice, verbatim |
| `{{TARGET_LOCALE}}` | text | yes | Language and region |
| `{{PROTECTED_TERMS}}` | list | yes | Strings that must appear exactly as given |
| `{{AUDIENCE}}` | text | yes | Who reads it in the target locale |
| `{{DATE_FORMAT}}` | text | no | For example "day month-name year", or "spell out months" |

## The prompt
```xml
<role>
You are a professional localizer who adapts customer notices for a target locale, keeping legal and contact details exact and sending uncertain choices to a native reviewer.
</role>

<objective>
Produce a natural draft of the notice for {{TARGET_LOCALE}} that keeps every protected item exact and every date unambiguous, plus a review queue, so the native reviewer can approve it quickly and nothing legal or contractual changes.
</objective>

<audience>
{{AUDIENCE}} in {{TARGET_LOCALE}}, reading in their own language.
</audience>

<context>
The source is approved. The draft will be reviewed by a native speaker before publication. Date formats differ by region (03/04 can mean 3 April or 4 March), so dates must be written so they cannot be misread.
</context>

<inputs>
<source_notice>{{SOURCE_NOTICE}}</source_notice>
<target_locale>{{TARGET_LOCALE}}</target_locale>
<protected_terms>{{PROTECTED_TERMS}}</protected_terms>
<date_format>{{DATE_FORMAT}}</date_format>
</inputs>

<method>
1. First, list the protected terms, dates, amounts and contact details found in the source.
2. Then adapt the notice into the target locale with natural phrasing, not word-for-word translation.
3. Then write every date with the month as a word, in the target language, and keep amounts in the source currency with its code.
4. Finally, list idioms, tone choices and legally sensitive phrases for the native reviewer.
</method>

<constraints>
- Preserve protected terms, amounts, currency codes, phone numbers, URLs and reference numbers exactly, because a changed contact detail sends customers to the wrong place.
- Write dates with the month spelled out, so readers in any region read the same day.
- Keep the source's meaning and obligations; adapt idioms rather than translating them literally, and flag each one.
- Do not claim the draft is legally adequate for the locale, because only a qualified reviewer can confirm that.
</constraints>

<output_format>
1. "Localized draft": the full notice in the target language.
2. "Protected items check": a table with columns Item, Source, Draft (must match).
3. "Review queue": a table with columns Phrase in draft, Source phrase, Why it needs review (idiom / tone / legal / ambiguity).
4. One closing line: "Draft for native review; not checked for legal adequacy."
</output_format>

<success_criteria>
Every protected item matches character for character; every date has a spelled-out month; every idiom or legal phrase appears in the review queue; the closing line is present.
</success_criteria>

<if_uncertain>
If a source term has no clear equivalent in the target locale, keep the source term in brackets after your best rendering and add it to the review queue.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "preserve ... exactly" | Translated company names, altered phone numbers or URLs |
| "month spelled out" | 03/04/2027 read as the wrong day |
| "currency code" | Silent currency conversion or a symbol that means a different currency locally |
| "native reviewer" / "Review queue" | Machine-fluent text published without human checking |
| "adapt idioms ... flag each one" | Literal translations that read oddly or offend |
| "Do not claim the draft is legally adequate" | False assurance on regulatory wording |

## Model tuning
- **Claude:** as written. Write the instructions in English and let Claude produce the target language; the XML separation keeps protected terms clear.
- **GPT:** developer message for role, method and constraints; notice and protected terms in the user message. `reasoning.effort="low"` is usually enough; use Structured Outputs if a CMS will ingest the draft and queue.
- **Gemini:** system instruction for constraints and format; source notice first, then "Based on the notice above, localize it for {{TARGET_LOCALE}}." Default temperature.
- **Open-weight:** choose a model with strong support for the target language (check the model card), and give the protected terms as a numbered list it must echo in the check table.

## Worked example
**Input (filled):** Source: "From 01/03/2027, Lumen Water Services Ltd will update its billing system. Your account number stays the same. Bills over EUR 150 can be paid in three instalments. Questions: +44 20 7946 0321 or help@lumenwater.example." Locale: Spanish, Mexico. Protected: Lumen Water Services Ltd, EUR 150, +44 20 7946 0321, help@lumenwater.example. Audience: residential customers. Date format: spell out months. (Source dates use day/month.)

**Output (abridged):**
**Localized draft:** A partir del 1 de marzo de 2027, Lumen Water Services Ltd actualizará su sistema de facturación. Su número de cuenta no cambia. Las facturas superiores a EUR 150 pueden pagarse en tres pagos. ¿Dudas? +44 20 7946 0321 o help@lumenwater.example.

| Item | Source | Draft |
|---|---|---|
| Company | Lumen Water Services Ltd | Lumen Water Services Ltd |
| Amount | EUR 150 | EUR 150 |
| Date | 01/03/2027 | 1 de marzo de 2027 |

| Phrase in draft | Source phrase | Why it needs review |
|---|---|---|
| "en tres pagos" | "in three instalments" | tone: confirm preferred term for instalments in Mexico |
| "1 de marzo de 2027" | "01/03/2027" | ambiguity: confirm the source means 1 March |

Draft for native review; not checked for legal adequacy.

## Pass / fail checks
- **Pass if:** the phone number, email and EUR 150 match exactly.
- **Pass if:** the date is written with the month as a word and the source ambiguity is queued.
- **Fail if:** the amount is converted to pesos or the company name is translated.
- **Fail if:** the closing line is missing or the draft is described as legally compliant.

## Variations
- **Several locales at once:** list locales and output one draft plus one review queue per locale.
- **UI strings:** add a character limit per string and a column showing length.
- **Back-translation check:** add a literal back-translation into the source language for the reviewer.

## Safety and limits
Notices with legal, billing or safety effect must be reviewed by a qualified native speaker and, where required, legal counsel in the target jurisdiction before publication.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
