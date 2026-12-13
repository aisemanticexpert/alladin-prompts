---
id: PS-047
title: Draft a landing page outline from approved claims only
category: Marketing and sales
category_slug: marketing-and-sales
techniques: [claims-ledger grounding, evidence placeholders, objection handling]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [APPROVED_CLAIMS, PRODUCT_NAME, TARGET_READER, PRIMARY_CTA, BRAND_VOICE]
keywords: [only, approved claims, claim ID, evidence needed, placeholder]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Marketing and sales"
---

# PS-047 · Draft a landing page outline from approved claims only

> **Use it when:** you need persuasive landing-page copy fast but the product only has an approved feature and claims list, and you want every statement traceable to it, with gaps marked for evidence rather than filled with invented results.

**Category:** Marketing and sales · **Technique:** Claims-ledger grounding, evidence placeholders · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- An approved claims list with IDs (C1, C2 ...), each marked approved or not approved, from whoever signs off marketing claims (legal, product or compliance).
- The product name and the one reader you are writing for.
- The primary call to action (for example "Book a 20-minute demo").
- Brand voice notes (two or three adjectives and any words to avoid).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_CLAIMS}}` | table | yes | ID, claim text, status (approved / not approved) |
| `{{PRODUCT_NAME}}` | text | yes | Product name |
| `{{TARGET_READER}}` | text | yes | Role and main concern |
| `{{PRIMARY_CTA}}` | text | yes | The action you want |
| `{{BRAND_VOICE}}` | text | no | Tone notes |

## The prompt
```xml
<role>
You are a conversion copywriter who works from a claims ledger, so legal review passes the first time.
</role>

<objective>
Write a landing-page outline for {{PRODUCT_NAME}} aimed at {{TARGET_READER}}, using only approved claims, with headline, benefits, proof placeholders, objections and a call to action, so the page persuades without stating anything the company cannot support. This matters because an invented statistic on a live page creates legal and trust problems that outweigh any conversion gain.
</objective>

<audience>
The page reader is {{TARGET_READER}}. The reviewer of your draft is a marketing lead and a claims approver.
</audience>

<context>
Brand voice: {{BRAND_VOICE}}. Call to action: {{PRIMARY_CTA}}.
</context>

<inputs>
<claims_ledger>{{APPROVED_CLAIMS}}</claims_ledger>
</inputs>

<method>
1. First, list the approved claims you will use and note any not-approved claims you will exclude.
2. Then write three headline options, each built on one approved claim.
3. Then write the page sections: subheadline, three benefits, proof block, objections, call to action, tagging each sentence with its claim ID.
4. Finally, list evidence needed: any place where a result, number or testimonial would strengthen the page but no approved claim exists.
</method>

<constraints>
- Use only claims marked approved, and tag each factual sentence with its claim ID, because the approver checks the page against the ledger.
- Where proof would help but none is approved, insert a placeholder such as "[EVIDENCE NEEDED: customer result on rescheduling time]" rather than writing a number, because invented performance figures are the most common compliance failure.
- Do not use not-approved claims, even reworded.
- Benefits may translate a feature into what it means for the reader, but must not add a measurable outcome the claim does not state.
- Keep headlines under 12 words and the full outline under 400 words, because landing pages are scanned, not read.
</constraints>

<output_format>
1. "Claims used / excluded": two short lists of IDs.
2. "Headline options": three, each with its claim ID.
3. "Page outline": Subheadline; Benefits (3 bullets, each with ID); Proof block (placeholders or approved proof); Objections (2-3 Q&A pairs with IDs); Call to action.
4. "Evidence needed": bullets.
</output_format>

<success_criteria>
Every factual sentence carries an approved claim ID; no number or outcome appears without an approved source; not-approved claims are absent; placeholders mark each evidence gap.
</success_criteria>

<if_uncertain>
If an approved claim is ambiguous (for example "faster" without saying faster than what), use its exact wording and add a question for the approver under Evidence needed.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only claims marked approved" | Copy drawing on features still in development |
| "claim ID" | Sentences that cannot be checked against the ledger |
| "EVIDENCE NEEDED" placeholder | Invented time-saved or ROI statistics |
| "even reworded" | Not-approved claims sneaking back in paraphrased |
| "must not add a measurable outcome" | Benefits that quietly promise results |
| "under 12 words" / "under 400 words" | Long, unscannable pages |

## Model tuning
- **Claude:** use as written; Claude follows the tagging rule closely. Provide the ledger as a Markdown table inside `<claims_ledger>`.
- **GPT:** developer message for role, constraints and format; ledger in the user turn. `text.verbosity="low"`; `reasoning.effort="low"`. Avoid adding "be bold and punchy" without the claims rule nearby, which can conflict.
- **Gemini:** system instruction for constraints and format; ledger first, then "Based on the claims ledger above, write the outline." Default temperature; include one example tagged benefit line.
- **Open-weight:** show one tagged sentence ("Reschedule from one screen [C1]") as an example and state word limits numerically; check the output for untagged numbers.

## Worked example
**Input (filled):** Product: HarborDesk. Reader: clinic reception manager worried about phone load. CTA: "Book a 20-minute demo". Voice: calm, practical; avoid "revolutionary". Ledger: C1 "Patients can reschedule online from a link in their reminder" (approved); C2 "Automatic SMS reminders 24 hours before appointments" (approved); C3 "Works with your existing phone number for SMS" (approved); C4 "Integrates with major EHR systems" (not approved, in development).

**Output (abridged):**
**Claims used / excluded:** used C1, C2, C3; excluded C4.
**Headline options:** 1. "Let patients reschedule themselves, straight from their reminder" [C1]. 2. "Reminders go out automatically, the day before" [C2]. 3. "Reminders from the number patients already know" [C3].
**Page outline:**
- Subheadline: Fewer rescheduling calls start with a link in every reminder. [C1]
- Benefits: Patients pick a new time online, without calling the desk [C1]; reminders go out 24 hours ahead without staff effort [C2]; messages come from your clinic's number [C3].
- Proof block: [EVIDENCE NEEDED: customer result on rescheduling calls] [EVIDENCE NEEDED: approved testimonial from a reception manager]
- Objections: "Will patients recognise the message?" They come from your existing number. [C3] "Does it work with our records system?" Ask us in the demo. (No approved claim.)
- CTA: Book a 20-minute demo.
**Evidence needed:** a measured outcome on call volume; approver to confirm whether "fewer rescheduling calls" in the subheadline is acceptable as an implication of C1.

## Pass / fail checks
- **Pass if:** C4 (EHR integration) is absent from the copy.
- **Pass if:** the proof block contains placeholders, not figures.
- **Fail if:** a phrase like "save 5 hours a week" appears.
- **Fail if:** a benefit sentence has no claim ID.

## Variations
- **Email or ad copy:** keep the ledger rule and change the output to three subject lines or three 90-character ads.
- **Regulated product:** add `{{REQUIRED_DISCLAIMERS}}` and require them verbatim near the CTA.
- **Localisation:** add `{{MARKET}}` and ask for claims to be checked against a market-specific ledger.

## Safety and limits
Advertising rules on claims and testimonials differ by country and sector; have the final page reviewed by whoever approves marketing claims, and by legal counsel for health, finance or other regulated products.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
