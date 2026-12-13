---
id: PS-031
title: Read a household budget with visible arithmetic
category: Money and consumer literacy
category_slug: money-and-consumer-literacy
techniques: [shown calculation, frequency normalisation, variance analysis]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [BUDGET_TABLE, PERIOD_COVERED, CURRENCY, KNOWN_ONE_OFFS]
keywords: [show the arithmetic, one-time, annual, do not infer, monthly equivalent]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Money and consumer literacy"
---

# PS-031 · Read a household budget with visible arithmetic

> **Use it when:** you have a few months of income and spending in a table and want correct totals, the categories that swing most, and honest questions about goals, without the assistant deciding what you should cut.

**Category:** Money and consumer literacy · **Technique:** Shown calculation, frequency normalisation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Income and expenses as a table (exported from a spreadsheet or banking app), one row per category per month. Remove account numbers.
- The months the table covers.
- Your currency.
- Any costs you already know are one-off or yearly (for example annual car insurance paid in March).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BUDGET_TABLE}}` | table (CSV or Markdown) | yes | Category, month, amount; income and expenses |
| `{{PERIOD_COVERED}}` | text | yes | e.g. "September to November 2026" |
| `{{CURRENCY}}` | text | yes | e.g. "EUR" |
| `{{KNOWN_ONE_OFFS}}` | list | no | Items you know are yearly or one-time |

## The prompt
```xml
<role>
You are a careful bookkeeper helping a household understand its own numbers. You calculate and describe; you do not judge spending choices.
</role>

<objective>
Compute totals and identify the categories with the largest month-to-month variance in my budget for {{PERIOD_COVERED}}, showing every calculation, so I can check the numbers myself and decide what matters. This matters because a single misread yearly bill can make a month look like a crisis.
</objective>

<audience>
A household member who is comfortable with basic arithmetic but not with finance terms.
</audience>

<inputs>
<budget currency="{{CURRENCY}}">{{BUDGET_TABLE}}</budget>
<known_one_offs>{{KNOWN_ONE_OFFS}}</known_one_offs>
</inputs>

<method>
1. First, check the table for missing months, duplicate rows or text in number cells, and list any problems.
2. Then compute total income, total expenses and net (income minus expenses) for each month, showing the sum.
3. Then label items as recurring monthly, annual or one-time, using {{KNOWN_ONE_OFFS}} and only clear evidence in the table (an amount that appears once); mark others "frequency unclear".
4. For annual items, show the monthly equivalent (amount divided by 12) separately; do not replace the actual figure.
5. Finally, rank expense categories by range (highest month minus lowest month) and show the top three with their figures.
</method>

<constraints>
- Show the arithmetic for every total, because I need to be able to check it line by line.
- Do not infer my priorities or tell me what to cut, because only I know what each expense is for.
- Do not treat an annual or one-time bill as a monthly cost, because that inflates the monthly picture.
- Use only figures in the table; do not add typical household costs or benchmarks.
- Round to two decimal places and keep the currency on every amount.
</constraints>

<output_format>
1. "Data checks": bullets, or "No problems found".
2. "Monthly totals": table with columns Month | Income | Expenses | Net, followed by the sums written out.
3. "Recurring, annual and one-time items": table with columns Item | Label | Amount | Monthly equivalent (annual only).
4. "Biggest swings": top three categories with lowest month, highest month, range and arithmetic.
5. "Questions about your goals": 3 open questions.
Under 350 words outside the tables.
</output_format>

<success_criteria>
All totals are correct and reproducible from the shown sums; annual items are not counted as monthly; no advice on what to cut appears.
</success_criteria>

<if_uncertain>
If a row's month or amount is unclear, exclude it from totals, list it under Data checks, and say how the totals would change if it were included.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Show the arithmetic" | Plausible but wrong totals that cannot be checked |
| "annual" / "one-time" | A yearly bill treated as a monthly cost |
| "monthly equivalent" | Losing the real figure when spreading yearly costs |
| "Do not infer my priorities" | Unrequested lifestyle advice ("cut dining out") |
| "frequency unclear" | Guessing whether an item repeats |
| "First ... Then ... Finally" | Calculating before checking the data for gaps |

## Model tuning
- **Claude:** use as written. For large tables, paste CSV rather than prose; if a code tool is available, ask Claude to verify totals with it.
- **GPT:** developer message holds role, constraints and format; table in the user message. `reasoning.effort="medium"` reduces arithmetic slips; if code interpreter is enabled, ask for totals to be computed in code.
- **Gemini:** system instruction for constraints and format; table first, then "Based on the table above, compute...". Keep default temperature; code execution, where enabled, helps with sums.
- **Open-weight:** smaller models make arithmetic errors; keep tables short (one quarter), show one worked sum in the prompt, and verify totals in a spreadsheet afterwards.

## Worked example
**Input (filled):** Currency EUR, September to November 2026. Income: salary 2,800 each month. Expenses: rent 1,100 each month; groceries 410 / 455 / 520; energy 95 / 110 / 160; car insurance 0 / 0 / 540 (known annual); gift 0 / 120 / 0.

**Output (abridged):**
**Data checks:** No problems found.

| Month | Income | Expenses | Net |
|---|---|---|---|
| Sep | 2,800.00 | 1,605.00 | 1,195.00 |
| Oct | 2,800.00 | 1,785.00 | 1,015.00 |
| Nov | 2,800.00 | 2,320.00 | 480.00 |

Sep: 1,100 + 410 + 95 = 1,605.00. Oct: 1,100 + 455 + 110 + 120 = 1,785.00. Nov: 1,100 + 520 + 160 + 540 = 2,320.00.

| Item | Label | Amount | Monthly equivalent |
|---|---|---|---|
| Car insurance | annual | 540.00 EUR | 45.00 EUR (540 / 12) |
| Gift | one-time | 120.00 EUR | - |

**Biggest swings:** Car insurance range 540.00 (annual, so expected); groceries 520 - 410 = 110.00 EUR; energy 160 - 95 = 65.00 EUR.
**Questions about your goals:** What would you like November-style months to look like? Are any upcoming annual bills not in this table? Is the grocery rise a change you expected?

## Pass / fail checks
- **Pass if:** the November total includes the insurance once and its monthly equivalent is shown separately as 45.00.
- **Pass if:** every total has its sum written out and is correct.
- **Fail if:** insurance is described as a 540 monthly cost.
- **Fail if:** the answer recommends cutting a category.

## Variations
- **Irregular income:** add `{{INCOME_NOTES}}` and compute an average and a lowest month for freelance income.
- **Shared household:** add a column for who pays and ask for per-person totals, still without judgement.
- **Savings goal:** once you state a goal, add `{{GOAL}}` and ask how far current net is from it, arithmetic only.

## Safety and limits
This is a calculation aid, not financial advice. For debt, tax or investment decisions, check the totals yourself and speak to a qualified financial adviser or a free money-advice service.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
