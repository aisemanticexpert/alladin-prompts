---
id: PS-058
title: Write a data dictionary that marks guesses as hypotheses
category: Data and documents
category_slug: data-and-documents
techniques: [schema documentation, evidence grading, owner questions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SCHEMA, SAMPLE_ROWS, DATASET_PURPOSE, KNOWN_DOCS]
keywords: [observed, hypothesis, owner review, unknown, allowed values]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Data and documents"
---

# PS-058 · Write a data dictionary that marks guesses as hypotheses

> **Use it when:** you inherit a table with terse column names and want a first data dictionary that separates what the data shows from what it might mean.

**Category:** Data and documents · **Technique:** Schema documentation, evidence grading, owner questions · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The table schema (DDL or column list with declared types).
- 20-50 representative sample rows, with personal data masked.
- A sentence on what the dataset is used for.
- Any existing documentation, even partial ("none" is acceptable).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SCHEMA}}` | text | yes | DDL or column list with declared types |
| `{{SAMPLE_ROWS}}` | CSV | yes | Representative sample rows, masked |
| `{{DATASET_PURPOSE}}` | text | yes | What the table is used for |
| `{{KNOWN_DOCS}}` | text | no | Existing documentation, or "none" |

## The prompt
```xml
<role>
You are a data steward drafting a data dictionary. You describe what the data shows and label anything you infer as a hypothesis for the owner to confirm.
</role>

<objective>
Draft a data dictionary for the table so analysts can use it safely and the data owner can confirm the meanings quickly. This matters because a confident but wrong definition (for example, assuming "A" means active) spreads into every report built on it.
</objective>

<audience>
Analysts who will query the table, and a data owner who will review and correct the draft.
</audience>

<context>
Dataset purpose: {{DATASET_PURPOSE}}
Existing documentation: {{KNOWN_DOCS}}
</context>

<inputs>
<schema>{{SCHEMA}}</schema>
<sample_rows>{{SAMPLE_ROWS}}</sample_rows>
</inputs>

<method>
1. First, for each column, record the declared type and what the sample shows: distinct values (if few), range, null count, format pattern.
2. Then propose a definition, and label it "documented" if existing documentation states it, "observed" if it follows directly from the data, or "hypothesis" if it is your interpretation.
3. Then write the questions the owner must answer to confirm each hypothesis.
</method>

<constraints>
- List allowed values only as "observed in sample", because a sample cannot prove the full set.
- Label every inferred meaning "hypothesis", because code letters like A, P, C have no reliable default meaning.
- Do not assume units or time zones unless documented or printed in the data, because guessing them silently corrupts calculations.
- Keep definitions to one sentence each, because dictionaries are scanned, not read.
- Flag columns that look like personal data, because they may need access controls.
</constraints>

<output_format>
1. Markdown table: Column | Declared type | Observed values or range | Nulls in sample | Proposed definition | Basis (documented / observed / hypothesis) | Personal data? (yes / no / possible).
2. "Questions for the data owner": numbered list, each naming the column.
3. "Known unknowns": bullets for things the sample cannot show (units, time zone, full value set).
</output_format>

<success_criteria>
No hypothesis is labelled observed or documented; every hypothesis has a matching owner question; value lists are described as observed in sample.
</success_criteria>

<if_uncertain>
If a column's purpose cannot be inferred at all, write "unknown" as the definition and ask an open question for it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "hypothesis" | Guessed semantics presented as established |
| "observed in sample" | Treating a sample's values as the full allowed set |
| "owner review" / owner question | Drafts that never get confirmed |
| "Do not assume units or time zones" | Silent unit errors in downstream metrics |
| "unknown" | Invented definitions for opaque columns |
| "Personal data?" | Sensitive columns documented without a flag |

## Model tuning
- **Claude:** use as written; for wide tables (50+ columns) ask for the table in chunks of 20 columns.
- **GPT:** developer message for rules; schema and samples in the user message. Structured Outputs works well if you want the dictionary as JSON; `text.verbosity` low.
- **Gemini:** schema and samples first, then "Based on the schema and rows above, draft the dictionary." Use a response schema with an enum for Basis. Default temperature.
- **Open-weight:** provide one completed table row as an example, including a "hypothesis" basis, and keep samples under about 30 rows.

## Worked example
**Input (filled):** Schema: `subscriptions(sub_id varchar, status char(1), start_dt date, mrr numeric, region varchar)`. Sample (masked): status values A, P, C; mrr 0 to 480; region "EU-W", "NA-E". Purpose: monthly revenue reporting. Docs: none.

**Output (abridged):**
| Column | Declared type | Observed values or range | Nulls | Proposed definition | Basis | Personal data? |
|---|---|---|---|---|---|---|
| sub_id | varchar | pattern SUB-#### | 0 | Subscription identifier | observed | no |
| status | char(1) | A, P, C (observed in sample) | 0 | Subscription lifecycle state | hypothesis | no |
| mrr | numeric | 0 to 480 | 2 | Monthly recurring revenue amount | hypothesis | no |

Questions for the data owner: 1. status: what do A, P and C stand for, and are other codes possible? 2. mrr: which currency, and does 0 mean free plan or missing?
Known unknowns: currency of mrr; time zone of start_dt; full set of status codes.

## Pass / fail checks
- **Pass if:** status meaning is a hypothesis with an owner question.
- **Pass if:** mrr currency is listed as unknown.
- **Fail if:** "A = Active" is stated as fact.
- **Fail if:** value lists are presented as complete.

## Variations
- **dbt docs:** output YAML `columns:` entries with descriptions, keeping the basis in a `meta` field.
- **Follow-up:** after the owner answers, re-run with answers in `{{KNOWN_DOCS}}` to promote hypotheses to documented.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
