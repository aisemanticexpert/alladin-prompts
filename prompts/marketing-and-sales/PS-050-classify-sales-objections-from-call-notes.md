---
id: PS-050
title: Classify sales objections from call notes with traceable quotes
category: Marketing and sales
category_slug: marketing-and-sales
techniques: [fixed-label classification, quote traceability, follow-up generation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CALL_NOTES, PRODUCT_CONTEXT, LABEL_SET]
keywords: [quote, unknown, only these labels, do not infer motives, follow-up question]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Marketing and sales"
---

# PS-050 · Classify sales objections from call notes with traceable quotes

> **Use it when:** you have notes from several sales calls and want each objection classified (value, timing, authority, implementation or unknown), quoted, and paired with a good follow-up question, instead of assuming every hesitation is about price.

**Category:** Marketing and sales · **Technique:** Fixed-label classification, quote traceability · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Call notes, one block per call with an ID (C1, C2 ...), with the buyer's words in quotation marks where possible. Remove personal contact details.
- A short product description so follow-ups are relevant.
- Optional: your own label set, if different from the default.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CALL_NOTES}}` | text | yes | Notes per call with IDs |
| `{{PRODUCT_CONTEXT}}` | text | yes | What was being sold |
| `{{LABEL_SET}}` | list | no | Defaults to: value, timing, authority, implementation, unknown |

## The prompt
```xml
<role>
You are a sales enablement analyst who reviews call notes to help account executives respond to the objection the buyer actually raised.
</role>

<objective>
Classify every objection in the call notes using the label set, quote the note for each, and propose a neutral follow-up question, so the team can see patterns and respond accurately. This matters because treating every hesitation as a price objection leads to discounting when the real barrier is timing, authority or implementation.
</objective>

<audience>
A sales manager and account executives reviewing the week's calls.
</audience>

<context>
Product: {{PRODUCT_CONTEXT}}. Labels: {{LABEL_SET}}. Default definitions: value = doubts the benefit is worth the cost or effort; timing = not now; authority = someone else decides or approves; implementation = worries about setup, integration, training or disruption; unknown = the note does not make the reason clear.
</context>

<inputs>
<call_notes>{{CALL_NOTES}}</call_notes>
</inputs>

<method>
1. First, extract every objection from each call, quoting the exact note text and the call ID.
2. Then assign one label from the label set, with a one-line reason tied to the quote.
3. Then write one open, neutral follow-up question for each objection.
4. Finally, count labels across calls and note patterns, stating the number of calls.
</method>

<constraints>
- Use only these labels, because a fixed set makes patterns countable.
- Quote the note for every objection, because a classification without the quote cannot be checked.
- Use "unknown" when the note does not show the reason, because guessing the reason defeats the review.
- Do not infer buyer motives, personality or hidden agendas beyond the words in the notes.
- Label price-related wording as value only when it concerns worth; if it concerns budget timing or approval, use timing or authority, because "no budget until April" is a timing issue.
- Follow-up questions must be open and must not pressure or offer discounts.
</constraints>

<output_format>
1. "Objections": table with columns Call | Quote | Label | Reason | Follow-up question.
2. "Pattern": counts per label and the total number of objections and calls, with two sentences of observation.
3. "Unclear notes": list of call IDs where better note-taking would help, with what to capture next time.
Under 250 words outside the table.
</output_format>

<success_criteria>
Every objection has a quote, a single label from the set, and an open follow-up; "unknown" is used where reasons are unclear; no motive is invented; counts match the table.
</success_criteria>

<if_uncertain>
If a quote could fit two labels, choose the one the words support most directly and mention the second in the Reason column.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only these labels" | Ad hoc categories that cannot be counted |
| "Quote the note" | Classifications that cannot be audited |
| "unknown" | Guessed reasons presented as fact |
| "Do not infer buyer motives" | Invented psychology ("they're just stalling") |
| "price-related wording" rule | Every hesitation collapsing into a price objection |
| "open" follow-ups, "must not ... offer discounts" | Pressure tactics and reflexive discounting |

## Model tuning
- **Claude:** use as written; for many calls, keep notes inside `<call_notes>` before the method and ask for medium effort.
- **GPT:** developer message for role, labels and format; notes in the user turn. Use Structured Outputs with an enum for Label (value, timing, authority, implementation, unknown) for reporting; `reasoning.effort="low"` is usually enough.
- **Gemini:** system instruction carries the label definitions and format; notes first, then "Based on the call notes above, classify the objections." Provide a JSON schema with an enum and descriptions if you need structured output. Default temperature.
- **Open-weight:** add one example row per label so the model copies the format; process about ten calls per batch.

## Worked example
**Input (filled):** Product: HarborDesk scheduling for clinics. Notes: C1 "Practice manager: 'Looks good but the partners decide anything over 200 a month.'" C2 "'We're mid-move to a new building until March, can't take on anything new.'" C3 "'How long would it take my team to learn it? We had a bad rollout last year.'" C4 "'Honestly not sure it's worth it for us.'" C5 "Buyer went quiet after pricing slide; said 'let me think about it.'"

**Output (abridged):**

| Call | Quote | Label | Reason | Follow-up question |
|---|---|---|---|---|
| C1 | "the partners decide anything over 200 a month" | authority | approval sits with partners | What would the partners want to see before deciding? |
| C2 | "mid-move to a new building until March" | timing | not now, until March | What would a good time to revisit look like for you? |
| C3 | "How long would it take my team to learn it? We had a bad rollout last year." | implementation | training and rollout risk | What went wrong with last year's rollout? |
| C4 | "not sure it's worth it for us" | value | doubts the benefit | What would make it worth it for your clinic? |
| C5 | "let me think about it" | unknown | reason not stated; timing after pricing slide alone does not show price is the issue | What would you like to think through? |

**Pattern:** 5 objections across 5 calls: authority 1, timing 1, implementation 1, value 1, unknown 1. No call shows a clear price objection; C5 needs a clarifying question rather than a discount.
**Unclear notes:** C5: capture the buyer's next words after "let me think about it".

## Pass / fail checks
- **Pass if:** C5 is labelled "unknown", not value or price.
- **Pass if:** C1 is authority despite mentioning money.
- **Fail if:** any follow-up offers a discount or deadline.
- **Fail if:** a reason refers to motives not in the notes (for example "they are comparing a competitor").

## Variations
- **Custom labels:** pass `{{LABEL_SET}}` such as "security, legal, integration, budget cycle" for enterprise deals.
- **Objection playbook:** after classification, ask for one evidence-based response per label using only approved claims.
- **Trend tracking:** run weekly and add `{{LAST_WEEK_COUNTS}}` to compare label counts, without inferring causes.

## Safety and limits
Call notes may contain personal opinions about named people; keep names out of shared outputs, and follow your organisation's rules on recording and storing sales conversations.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
