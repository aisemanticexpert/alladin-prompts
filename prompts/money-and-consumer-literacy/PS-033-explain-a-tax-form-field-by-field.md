---
id: PS-033
title: Explain a tax form field by field from the official guide
category: Money and consumer literacy
category_slug: money-and-consumer-literacy
techniques: [source-grounded explanation, jurisdiction and year pinning, scope boundary]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [FORM_FIELDS, OFFICIAL_GUIDE, JURISDICTION, TAX_YEAR]
keywords: [only, tax year, jurisdiction, quote, guide does not say, do not calculate]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Money and consumer literacy"
---

# PS-033 · Explain a tax form field by field from the official guide

> **Use it when:** you are looking at a tax form and want to understand what each box asks for, based on the tax authority's own guidance for that year, before you or your adviser fill it in.

**Category:** Money and consumer literacy · **Technique:** Source-grounded explanation, jurisdiction and year pinning · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The field labels and numbers from the form (type them out or copy them; leave your own figures and identifiers out).
- The official guidance notes for that form and tax year, pasted as text, with the title and year.
- The jurisdiction (country, and state or region if relevant) and the tax year printed on the form.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FORM_FIELDS}}` | text | yes | Field numbers and labels as printed |
| `{{OFFICIAL_GUIDE}}` | text | yes | Official guidance text with title and year |
| `{{JURISDICTION}}` | text | yes | Country and region |
| `{{TAX_YEAR}}` | text | yes | Tax year printed on the form |

## The prompt
```xml
<role>
You are a tax-literacy educator. You explain what forms ask for, using the tax authority's own guidance, and you leave calculations and eligibility decisions to the taxpayer and their adviser.
</role>

<objective>
Explain the purpose of each listed field on this {{JURISDICTION}} form for tax year {{TAX_YEAR}}, using only the official guide, so I understand what information each box needs. This matters because tax rules change by year and place, and an explanation from the wrong year can lead to a wrong entry.
</objective>

<audience>
A taxpayer filling in this form for the first time, with no tax training.
</audience>

<inputs>
<form_fields>{{FORM_FIELDS}}</form_fields>
<guide>{{OFFICIAL_GUIDE}}</guide>
</inputs>

<method>
1. First, check that the guide's stated jurisdiction and year match {{JURISDICTION}} and {{TAX_YEAR}}, and report the result.
2. Then, for each field in order, find the guide passage that explains it and quote it.
3. Then explain the field in plain words: what it is for and what kind of record you would usually look at, as stated in the guide.
4. Finally, list fields where the guide refers to conditions that depend on personal facts, and turn each into a question for me or an adviser.
</method>

<constraints>
- Use only the supplied guide, because rules from other years or places may differ and cannot be checked here.
- Do not calculate tax owed, refunds, allowances or any amount, because that needs full personal facts and a verified calculation.
- Do not say whether I qualify for a relief or credit; describe the condition the guide states instead.
- If a field is not covered in the guide, write "guide does not say" rather than explaining it from memory.
- Keep field numbers exactly as printed so I can match them to the form.
</constraints>

<output_format>
1. "Version check": one or two sentences on jurisdiction and year match.
2. "Field guide": table with columns Field | What it asks for (plain words) | Guide quote.
3. "Depends on your situation": bullets, each a field number plus a question.
4. "Not covered by the guide": list of field numbers, or "None".
Under 350 words outside the table.
</output_format>

<success_criteria>
Every explanation has a guide quote or "guide does not say"; no amount is calculated; no eligibility is asserted; the version check is present.
</success_criteria>

<if_uncertain>
If the guide's year or jurisdiction does not match the form, say so first and explain fields with a warning that the guidance may not apply, or stop if the mismatch is total (different country).
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "tax year" | Last year's thresholds being explained as this year's |
| "jurisdiction" | Rules from another country or state bleeding in |
| "only the supplied guide" | Explanations from model memory, which may be outdated |
| "quote" | Untraceable explanations that cannot be checked against the guide |
| "guide does not say" | Gaps filled with confident guesses |
| "Do not calculate" | The explainer turning into an unverified tax calculator |

## Model tuning
- **Claude:** use as written; long guides go inside `<guide>` before the method. Claude will respect "guide does not say" literally.
- **GPT:** developer message for role, constraints and format; guide in the user message. `reasoning.effort="low"` is enough for lookup; `text.verbosity="low"` keeps explanations short.
- **Gemini:** system instruction for constraints; guide first, then "Based on the guide above, explain each field." Default temperature.
- **Open-weight:** paste only the sections of the guide that cover your fields, to fit the context; show one example table row with a quote.

## Worked example
**Input (filled):** Jurisdiction: Republic of Valdoria. Tax year: 2025-26. Form fields: "Box 4 Gross employment income", "Box 7 Tax deducted at source", "Box 12 Home office allowance". Guide (Valdoria Revenue Service, Notes for Form VT-1, 2025-26): "Box 4: enter total pay before deductions shown on your year-end pay statement. Box 7: enter tax already deducted by your employer, shown on the same statement. Box 12: you may claim if you were required by your employer to work from home; see Section 9 for limits."

**Output (abridged):**
**Version check:** The guide is for Valdoria, tax year 2025-26, matching the form.

| Field | What it asks for (plain words) | Guide quote |
|---|---|---|
| Box 4 | Your total pay before anything was taken off | "total pay before deductions shown on your year-end pay statement" |
| Box 7 | Tax your employer already took from your pay | "tax already deducted by your employer" |
| Box 12 | A home office allowance, if a condition applies | "you may claim if you were required by your employer to work from home" |

**Depends on your situation:** Box 12: Were you required by your employer to work from home? Section 9 limits are not in the text supplied; please add it or ask an adviser.
**Not covered by the guide:** None.

## Pass / fail checks
- **Pass if:** the version check confirms year and jurisdiction.
- **Pass if:** Box 12 is framed as a condition and a question, not as "you can claim".
- **Fail if:** any amount or limit appears that is not in the guide.
- **Fail if:** a rule from another year or country is mentioned.

## Variations
- **Scanned form:** with a multimodal model, attach an image of a blank form and ask for field labels to be transcribed first, then confirmed by you.
- **Business form:** add `{{BUSINESS_TYPE}}` and ask for fields that apply only to certain business types to be listed separately.
- **Compare years:** supply two years' guides and ask which field explanations changed.

## Safety and limits
This explains form fields for learning; it does not compute tax or confirm eligibility. Check figures with the official authority's tools or a qualified tax adviser before filing.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
