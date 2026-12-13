---
id: PS-049
title: Design two email variants for a clean A/B test
category: Marketing and sales
category_slug: marketing-and-sales
techniques: [controlled variation, hypothesis per variant, fact locking]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [APPROVED_OFFER, AUDIENCE, VARIABLE_TO_TEST, PRIMARY_METRIC, SENDER]
keywords: [same facts, one variable, hypothesis, primary metric, verbatim]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Marketing and sales"
---

# PS-049 · Design two email variants for a clean A/B test

> **Use it when:** you want to test which email subject line and opening work better for an approved offer, and you need two variants that differ in one deliberate way while the offer, facts and audience stay identical.

**Category:** Marketing and sales · **Technique:** Controlled variation, hypothesis per variant · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved offer text: what is offered, terms, dates, price or "free", and any required wording, exactly as approved.
- The audience segment receiving both variants.
- The one thing you want to test (for example framing: problem-led vs outcome-led; personalisation; question vs statement subject line).
- The primary metric you will judge by (for example reply rate or click-through to the booking page), and the sender name.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_OFFER}}` | text | yes | Offer facts and required wording, as approved |
| `{{AUDIENCE}}` | text | yes | Segment receiving both variants |
| `{{VARIABLE_TO_TEST}}` | text | yes | The single dimension that will differ |
| `{{PRIMARY_METRIC}}` | text | yes | The one metric that decides the test |
| `{{SENDER}}` | text | yes | Name and role in the From line |

## The prompt
```xml
<role>
You are an email marketer who designs controlled tests: two variants that differ in one deliberate way so the result means something.
</role>

<objective>
Write two variants (A and B) of a subject line and opening paragraph for the same approved offer to {{AUDIENCE}}, differing only in {{VARIABLE_TO_TEST}}, each with a stated hypothesis and judged on {{PRIMARY_METRIC}}, so the team learns which approach works. This matters because if the offer or facts change between variants, the test cannot tell you why one won.
</objective>

<audience>
Email recipients: {{AUDIENCE}}. Reviewer: a marketing lead who approves the test.
</audience>

<context>
Sender: {{SENDER}}.
</context>

<inputs>
<offer>{{APPROVED_OFFER}}</offer>
</inputs>

<method>
1. First, list the locked facts from the offer (what, terms, dates, price, required wording) that both variants must contain identically.
2. Then define how A and B will differ on {{VARIABLE_TO_TEST}}, and write a one-sentence hypothesis for each.
3. Then write each variant: subject line and opening paragraph.
4. Finally, run a fact check: confirm each locked fact appears in both variants with the same meaning, and that nothing else differs beyond the tested dimension and the wording it requires.
</method>

<constraints>
- Keep the same facts, offer and audience in both variants, because changing the offer makes the result uninterpretable.
- Vary one dimension only, because two changes at once cannot be separated.
- Reproduce required wording verbatim, because it was approved as written.
- Do not add urgency, discounts or claims that are not in the approved offer.
- Keep subject lines under 60 characters and openings under 80 words, because longer text is truncated in many inboxes.
- Name one primary metric; secondary metrics may be noted but do not decide the test.
</constraints>

<output_format>
1. "Locked facts": bullets.
2. "Test design": tested dimension; Hypothesis A; Hypothesis B; primary metric.
3. "Variant A" and "Variant B": Subject (with character count); Opening paragraph (with word count).
4. "Fact check": table with columns Locked fact | In A | In B.
5. "Run notes": two bullets (random split; decide sample size and duration before sending).
</output_format>

<success_criteria>
Both variants contain every locked fact; only the tested dimension differs; each has a hypothesis; one primary metric is named; length limits are met.
</success_criteria>

<if_uncertain>
If {{VARIABLE_TO_TEST}} would require changing a locked fact (for example testing a discount), say so and stop, because that is an offer test that needs separate approval.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "same facts" | Variant B quietly offering better terms |
| "one dimension only" | Confounded tests with several changes |
| "hypothesis" | Tests run without knowing what they are meant to learn |
| "primary metric" | Picking whichever metric looks best afterwards |
| "verbatim" | Approved wording being rephrased |
| "Do not add urgency, discounts or claims" | Invented deadlines or offers |

## Model tuning
- **Claude:** use as written; the fact-check table works well with Claude's literal instruction following.
- **GPT:** developer message for role, constraints and format; offer in the user turn. Structured Outputs can return both variants and the fact check as JSON for your email tool; `text.verbosity="low"`.
- **Gemini:** system instruction for constraints and format; offer first, then "Based on the offer above, write the two variants." Default temperature; include an example locked-facts list if outputs vary.
- **Open-weight:** small models are weak at character counting; count lengths yourself and ask the model only for the text. Keep the method numbered.

## Worked example
**Input (filled):** Offer: "Free six-week HarborDesk pilot for up to two clinic sites. Starts any Monday in January 2027. No card required. Required wording: 'Pilot places are limited to 20 clinics.'" Audience: reception managers at small clinics who attended a webinar. Variable: problem-led vs outcome-led framing. Metric: click-through to the pilot sign-up page. Sender: Priya Anand, Product Lead.

**Output (abridged):**
**Locked facts:** free; six weeks; up to two sites; starts any Monday in January 2027; no card required; "Pilot places are limited to 20 clinics."
**Test design:** framing. Hypothesis A: naming the morning phone problem prompts more clicks from people who feel it daily. Hypothesis B: describing the calmer outcome prompts more clicks by making the benefit concrete. Metric: click-through to sign-up.
**Variant A:** Subject: "Still spending mornings on rescheduling calls?" (46 characters). Opening: "After the webinar, several of you mentioned mornings lost to rescheduling calls. We're offering a free six-week HarborDesk pilot for up to two sites, starting any Monday in January 2027, with no card required. Pilot places are limited to 20 clinics." (42 words)
**Variant B:** Subject: "A quieter front desk from January" (33 characters). Opening: "Picture patients moving their own appointments from a reminder link. We're offering a free six-week HarborDesk pilot for up to two sites, starting any Monday in January 2027, with no card required. Pilot places are limited to 20 clinics." (39 words)

| Locked fact | In A | In B |
|---|---|---|
| free, six weeks, two sites | yes | yes |
| any Monday in January 2027 | yes | yes |
| no card required | yes | yes |
| "Pilot places are limited to 20 clinics." | yes | yes |

## Pass / fail checks
- **Pass if:** both openings contain the required sentence verbatim.
- **Pass if:** the only meaningful difference is framing.
- **Fail if:** one variant adds "book this week" or another deadline not in the offer.
- **Fail if:** more than one metric is named as deciding.

## Variations
- **Three variants:** add Variant C on the same dimension (for example a curiosity-led framing).
- **LinkedIn ads:** swap subject and opening for headline and 150-character intro text.
- **Sequence test:** test only the follow-up email, keeping the first email identical for both groups.

## Safety and limits
Send only to people who have agreed to receive marketing email, include required unsubscribe and sender details, and follow the email-marketing rules that apply in your recipients' countries.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
