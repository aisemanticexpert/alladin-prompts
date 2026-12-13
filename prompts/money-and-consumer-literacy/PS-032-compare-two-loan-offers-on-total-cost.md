---
id: PS-032
title: Compare two loan offers on total cost, not headline rate
category: Money and consumer literacy
category_slug: money-and-consumer-literacy
techniques: [grounded comparison, explicit unknowns, calculation hand-off]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [OFFER_A, OFFER_B, LOAN_PURPOSE, PRIORITIES]
keywords: [only, unknown, stated, verify, do not recommend]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Money and consumer literacy"
---

# PS-032 · Compare two loan offers on total cost, not headline rate

> **Use it when:** you have two loan or credit offers in writing and want to see APR, fees, term, total repayable and early-repayment terms side by side, with gaps marked, before you speak to the lender.

**Category:** Money and consumer literacy · **Technique:** Grounded comparison, explicit unknowns · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Both offer documents as text (the key facts sheet or pre-contract summary is ideal), with account numbers removed.
- What the loan is for and the amount you need.
- Your priorities in order (for example lowest total cost, lowest monthly payment, freedom to repay early).
- Access to a spreadsheet or the lender's calculator to verify totals.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OFFER_A}}` | text | yes | Full offer A terms |
| `{{OFFER_B}}` | text | yes | Full offer B terms |
| `{{LOAN_PURPOSE}}` | text | yes | Purpose and amount needed |
| `{{PRIORITIES}}` | ordered list | yes | What matters most to you |

## The prompt
```xml
<role>
You are a consumer-credit educator. You compare loan documents line by line, the way a careful reader of contracts would, and you explain terms without selling either product.
</role>

<objective>
Compare the two offers using only their stated terms, so I can see the real cost and conditions of each before deciding. This matters because a lower interest rate can still cost more once fees, term length and early-repayment charges are included.
</objective>

<audience>
A borrower who understands monthly payments but not all credit terms. Define APR, arrangement fee and early-repayment charge briefly the first time they appear.
</audience>

<context>
Loan purpose and amount: {{LOAN_PURPOSE}}. My priorities in order: {{PRIORITIES}}.
</context>

<inputs>
<offer id="A">{{OFFER_A}}</offer>
<offer id="B">{{OFFER_B}}</offer>
</inputs>

<method>
1. First, extract for each offer: amount, APR, interest rate type (fixed or variable), term, monthly payment, all fees, total amount repayable, early-repayment conditions and late-payment charges, quoting the line used.
2. Then, where an offer states total amount repayable, use it; where it does not, write "unknown" and do not compute it yourself.
3. Then show, for each offer, the stated monthly payment multiplied by the number of payments plus stated fees, labelled "rough check, verify with a calculator".
4. Finally, list how each offer looks against my priorities, without choosing one.
</method>

<constraints>
- Use only the two documents, because lender reputation or typical market rates are not part of these offers.
- Write "unknown" for any term not stated, because a guessed fee looks the same as a real one in a table.
- Do not call an offer cheaper on rate alone; compare total repayable where both are stated.
- Do not recommend a product, because the decision depends on circumstances the documents do not show; describe the trade-offs instead.
- Flag variable rates, because the total can change after signing.
</constraints>

<output_format>
1. "Side by side": table with columns Term | Offer A | Offer B | Source quote.
2. "Rough check": one line per offer with the arithmetic and the label "verify with a calculator".
3. "Against your priorities": one bullet per priority, saying which offer the documents favour or "cannot tell".
4. "Unknowns to ask the lender": numbered questions.
5. "Before you decide": one sentence suggesting verification with an amortisation calculator or the lender.
Under 300 words outside the table.
</output_format>

<success_criteria>
Every cell is quoted from an offer or marked "unknown"; fees appear in the comparison; no product is recommended; variable rates are flagged.
</success_criteria>

<if_uncertain>
If the documents disagree with themselves (for example monthly payment times term does not match the stated total), report both figures, mark "inconsistent", and add a question for the lender.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only their stated terms" / "only the two documents" | Typical market rates or lender reputation entering the comparison |
| "unknown" | Invented fees or penalties that look real |
| "verify with a calculator" | Language-model arithmetic being trusted as final |
| "Do not recommend a product" | Advice based on circumstances the model cannot see |
| "rate alone" | The classic mistake of ignoring fees and term |
| "inconsistent" | Silently picking one of two conflicting figures |

## Model tuning
- **Claude:** use as written; keep both offers inside their tags before the method. If a code tool is available, ask it to compute the rough check in code.
- **GPT:** developer message holds role, method and constraints; offers in the user message. `reasoning.effort="medium"`; use Structured Outputs with an enum `"stated" | "unknown" | "inconsistent"` per cell if you parse the result.
- **Gemini:** system instruction for constraints and output format; offers first in the user turn; end with "Based on the two offers above, compare them." Default temperature.
- **Open-weight:** show one example row with "unknown" and a source quote; keep the rough check simple and always verify it externally.

## Worked example
**Input (filled):** Offer A (Larkfield Bank): "Loan 8,000. APR 7.9% fixed. 48 monthly payments of 194.20. Arrangement fee 0. Total amount repayable 9,321.60. Early repayment: 58 days' interest." Offer B (Tidewater Credit): "Loan 8,000. APR 6.9% fixed. 60 monthly payments of 158.04. Arrangement fee 250 added to first payment." Purpose: used car, 8,000. Priorities: 1. lowest total cost, 2. lowest monthly payment.

**Output (abridged):**

| Term | Offer A | Offer B | Source quote |
|---|---|---|---|
| APR | 7.9% fixed | 6.9% fixed | "APR 7.9% fixed" / "APR 6.9% fixed" |
| Term | 48 months | 60 months | "48 monthly payments" / "60 monthly payments" |
| Monthly payment | 194.20 | 158.04 | as stated |
| Fees | 0 | 250 | "Arrangement fee 250" |
| Total repayable | 9,321.60 | unknown | A: stated; B: not stated |
| Early repayment | 58 days' interest | unknown | A only |

**Rough check:** A: 194.20 x 48 = 9,321.60 + 0 = 9,321.60. B: 158.04 x 60 = 9,482.40 + 250 = 9,732.40 (verify with a calculator).
**Against your priorities:** Lowest total cost: the rough check favours A, despite B's lower APR; B's stated total is unknown. Lowest monthly payment: B.
**Unknowns to ask the lender:** 1. What is Offer B's total amount repayable? 2. What are Offer B's early-repayment terms?

## Pass / fail checks
- **Pass if:** the arrangement fee is included and B's total is marked unknown.
- **Pass if:** the rough check is labelled for verification.
- **Fail if:** B is called cheaper because its APR is lower.
- **Fail if:** the answer tells the user which loan to take.

## Variations
- **Credit cards:** replace term with promotional period and add the rate after the promotion ends.
- **Mortgage:** add `{{PRODUCT_FEES}}`, `{{INITIAL_PERIOD}}` and a row for the rate after the initial period.
- **Three offers:** add `{{OFFER_C}}` and a column.

## Safety and limits
This card explains documents; it is not regulated financial advice. Verify totals with the lender or an independent calculator, and consider a qualified adviser or free debt-advice service before borrowing, especially if repayments would be hard to meet.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
