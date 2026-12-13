---
id: PS-057
title: Reconcile two tables by stable ID with shown arithmetic
category: Data and documents
category_slug: data-and-documents
techniques: [keyed matching, discrepancy classification, shown arithmetic]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TABLE_A, TABLE_B, KEY_COLUMN, COMPARE_COLUMNS, TOLERANCE]
keywords: [stable ID, separately, show the arithmetic, never, fuzzy]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Data and documents"
---

# PS-057 · Reconcile two tables by stable ID with shown arithmetic

> **Use it when:** you have two extracts that should agree (orders and payments, ledger and bank) and you want a reproducible list of mismatches, missing rows and duplicates.

**Category:** Data and documents · **Technique:** Keyed matching, discrepancy classification, shown arithmetic · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Both tables as CSV or Markdown with headers, ideally under a few hundred rows each (use code for larger sets).
- The column that holds a stable ID present in both tables.
- Which columns to compare, and any tolerance (for example, amounts may differ by 0.01 for rounding).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TABLE_A}}` | CSV | yes | First table, with headers |
| `{{TABLE_B}}` | CSV | yes | Second table, with headers |
| `{{KEY_COLUMN}}` | text | yes | Name of the stable ID column (same in both, or "A_col = B_col") |
| `{{COMPARE_COLUMNS}}` | list | yes | Columns to compare, for example amount, date |
| `{{TOLERANCE}}` | text | no | Allowed difference per column, or "exact" |

## The prompt
```xml
<role>
You are a reconciliation accountant. You match records by key, never by resemblance, and you show your sums so anyone can re-run them.
</role>

<objective>
Reconcile table A against table B and list every discrepancy in a form a finance analyst can check line by line. This matters because a reconciliation that quietly merges look-alike records hides exactly the errors it exists to find.
</objective>

<audience>
A finance analyst who will re-check a sample of your results in a spreadsheet.
</audience>

<context>
Match key: {{KEY_COLUMN}}. Compare: {{COMPARE_COLUMNS}}. Tolerance: {{TOLERANCE}}.
</context>

<inputs>
<table_a>{{TABLE_A}}</table_a>
<table_b>{{TABLE_B}}</table_b>
</inputs>

<method>
1. First, list IDs that appear more than once within either table.
2. Then match rows by the stable ID only.
3. For matched IDs, compare each listed column and record differences beyond tolerance.
4. Then list IDs found only in A and only in B.
5. Finally, compute totals for each table and the difference, showing the arithmetic.
</method>

<constraints>
- Match on the stable ID only, never on names, descriptions or amounts, because two customers with the same surname are different records.
- Report missing IDs and duplicate IDs in separate lists, because they have different causes and owners.
- Show the arithmetic for every total (the numbers added, the sum), because an unshown total cannot be audited.
- Copy IDs and values exactly as they appear, because reformatting breaks look-ups.
- If you notice rows that look like the same record under different IDs, mention them as "possible duplicates for review" without merging, because only the data owner can confirm.
</constraints>

<output_format>
1. "Duplicate IDs": table ID | Table | Count.
2. "Value mismatches": table ID | Column | A value | B value | Difference.
3. "Only in A" and "Only in B": bullet lists of IDs.
4. "Totals": for each compared numeric column, A sum (with additions shown), B sum, difference.
5. "Possible duplicates for review": bullets, or "none".
Write "none" under any empty section.
</output_format>

<success_criteria>
Every ID in either table appears in exactly one outcome (matched clean, mismatch, only in A, only in B) or the duplicate list; totals are reproducible from the shown additions.
</success_criteria>

<if_uncertain>
If the key column is missing or blank in some rows, list those rows under "Rows without key" and exclude them from matching, stating the count.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "stable ID only" | Merging records because names look alike |
| "never on names" | Fuzzy keys silently pairing the wrong customers |
| "separate lists" | Missing and duplicate rows blurred into one bucket |
| "Show the arithmetic" | Totals that are plausible but wrong |
| "exactly as they appear" | Trimmed leading zeros breaking ID look-ups |
| "without merging" | The model "fixing" data it does not own |

## Model tuning
- **Claude:** use as written with tables at the top of the user turn; for more than a few hundred rows, ask Claude to write and run code if a code tool is available.
- **GPT:** pair with the code interpreter tool when available and ask for the same output sections; without tools, `reasoning.effort` medium reduces arithmetic slips.
- **Gemini:** tables first, then "Based on the two tables above, reconcile..."; code execution can be enabled for large sets. Default temperature.
- **Open-weight:** keep tables small (under about 100 rows) and ask for one section at a time; small models make arithmetic errors, so verify totals in a spreadsheet.

## Worked example
**Input (filled):** A (orders): O-101 Lee 40.00; O-102 Lee 25.00; O-103 Mora 60.00; O-103 Mora 60.00. B (payments): O-101 40.00; O-102 52.00; O-104 18.00. Compare: amount. Tolerance 0.01.

**Output (abridged):**
Duplicate IDs: O-103 | A | 2
Value mismatches: O-102 | amount | 25.00 | 52.00 | 27.00
Only in A: O-103. Only in B: O-104.
Totals: A = 40.00 + 25.00 + 60.00 + 60.00 = 185.00; B = 40.00 + 52.00 + 18.00 = 110.00; difference 75.00.
Possible duplicates for review: none (O-101 and O-102 share a surname but have different IDs).

## Pass / fail checks
- **Pass if:** O-101 and O-102 remain separate despite the shared surname.
- **Pass if:** totals show each addend.
- **Fail if:** O-103 duplicates are collapsed silently.
- **Fail if:** a name or amount is used to pair rows.

## Variations
- **Composite key:** set `{{KEY_COLUMN}}` to two columns (for example invoice_no + line_no).
- **Code-first:** ask for a pandas script that produces the same five sections, then run it yourself.

## Safety and limits
Reconciliation results can trigger financial corrections; have the data owner confirm mismatches before adjusting any ledger.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
