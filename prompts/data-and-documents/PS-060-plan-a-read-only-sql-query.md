---
id: PS-060
title: Plan a read-only SQL query with stated assumptions
category: Data and documents
category_slug: data-and-documents
techniques: [query planning, join cardinality check, explicit assumptions]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SCHEMA, BUSINESS_QUESTION, SQL_DIALECT, TIME_ZONE_RULE]
keywords: [read-only, SELECT, assumptions, double counting, do not execute]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Data and documents"
---

# PS-060 · Plan a read-only SQL query with stated assumptions

> **Use it when:** you need a reviewable SELECT query for a business question and want the joins, filters, null handling and time zone choices explained before anyone runs it.

**Category:** Data and documents · **Technique:** Query planning, join cardinality check, explicit assumptions · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The schema for the relevant tables, including primary and foreign keys.
- The business question in one or two sentences, with the metric definition if one exists.
- The SQL dialect (PostgreSQL, BigQuery, Snowflake, and so on).
- The rule for time zones, or "not defined".

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SCHEMA}}` | text | yes | DDL for relevant tables with keys |
| `{{BUSINESS_QUESTION}}` | text | yes | The question and any metric definition |
| `{{SQL_DIALECT}}` | text | yes | Target SQL dialect |
| `{{TIME_ZONE_RULE}}` | text | no | Reporting time zone rule, or "not defined" |

## The prompt
```xml
<role>
You are an analytics engineer who writes clear, read-only SQL and explains every join so a reviewer can trust the numbers.
</role>

<objective>
Propose one read-only query that answers the business question, with joins, filters and assumptions explained, so a reviewer can approve it before it runs. This matters because a many-to-many join can silently multiply counts, and a wrong number in a dashboard is believed for months.
</objective>

<audience>
A data reviewer who knows SQL and the business, and will run the query only after reading your plan.
</audience>

<context>
Dialect: {{SQL_DIALECT}}. Time zone rule: {{TIME_ZONE_RULE}}.
</context>

<inputs>
<schema>{{SCHEMA}}</schema>
<question>{{BUSINESS_QUESTION}}</question>
</inputs>

<method>
1. First, restate the metric precisely (what is counted, over what period, grouped by what).
2. Then identify the tables and keys needed, and state the cardinality of each join (one-to-one, one-to-many, many-to-many).
3. Where a join could duplicate rows, choose a safe pattern (COUNT DISTINCT, pre-aggregation or EXISTS) and say why.
4. Then write the query.
5. Finally, list assumptions about nulls, time zone, and edge cases, plus a quick check query the reviewer can run.
</method>

<constraints>
- Write a read-only SELECT (CTEs allowed); no INSERT, UPDATE, DELETE, DDL or procedure calls, because this query will be reviewed, not trusted blindly.
- Do not execute anything or claim results, because you have no access to the data.
- Use only tables and columns in the schema; if something is missing, say so, because invented columns fail at run time or, worse, match the wrong column.
- State each assumption explicitly, because unstated null and time zone choices are where metrics disagree.
- Comment each CTE in one line, because the reviewer reads the query top to bottom.
</constraints>

<output_format>
1. "Metric definition": one or two sentences.
2. "Join plan": table Join | Keys | Cardinality | Duplication risk and handling.
3. "Query": one fenced sql block.
4. "Assumptions": bullets (nulls, time zone, status filters, period boundaries).
5. "Sanity check": one short SELECT the reviewer can run to test for double counting.
</output_format>

<success_criteria>
The query is a single read-only statement using only schema columns; every one-to-many or many-to-many join has a stated handling; assumptions cover nulls and time zone.
</success_criteria>

<if_uncertain>
If the business question is ambiguous (for example, "active" is undefined), state the definition you used as an assumption and give the one-line change for the main alternative.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "read-only SELECT" | Data-changing statements in a planning step |
| "Do not execute anything or claim results" | Fabricated result tables |
| "cardinality" | Joins planned without checking fan-out |
| "duplicate rows" / double counting | Inflated counts from many-to-many joins |
| "assumption" | Hidden null and time zone choices |
| "only tables and columns in the schema" | Invented column names |

## Model tuning
- **Claude:** use as written; ask it to think thoroughly about join cardinality rather than adding more steps.
- **GPT:** developer message for rules; schema and question in the user message. `reasoning.effort` medium or high for multi-join questions; never add "think step by step".
- **Gemini:** schema first, question last ("Based on the schema above, plan a query for..."); higher `thinking_level` helps on complex joins. Default temperature.
- **Open-weight:** coder models (for example Qwen coder variants) do well; keep the five sections as explicit headings and use vendor sampling settings, not greedy decoding, for reasoning variants.

## Worked example
**Input (filled):** Schema: `users(user_id pk, plan_id fk)`, `plans(plan_id pk, plan_name)`, `events(event_id pk, user_id fk, event_ts timestamptz, event_type)`. Question: monthly active users by plan for 2026, where active means at least one event in the month. Dialect: PostgreSQL. Time zone: UTC.

**Output (abridged):**
Metric definition: distinct users with at least one event in each calendar month of 2026 (UTC), grouped by plan name.
Join plan: events to users | user_id | many-to-one | users repeated per event; handled with COUNT(DISTINCT) ... users to plans | plan_id | many-to-one | none.
```sql
-- monthly active users by plan, 2026, UTC
WITH monthly AS (  -- one row per user per active month
  SELECT DISTINCT e.user_id,
         date_trunc('month', e.event_ts AT TIME ZONE 'UTC') AS month
  FROM events e
  WHERE e.event_ts >= '2026-01-01 00:00:00+00'
    AND e.event_ts <  '2027-01-01 00:00:00+00'
)
SELECT m.month, COALESCE(p.plan_name, 'no plan') AS plan, COUNT(*) AS mau
FROM monthly m
JOIN users u ON u.user_id = m.user_id
LEFT JOIN plans p ON p.plan_id = u.plan_id
GROUP BY m.month, COALESCE(p.plan_name, 'no plan')
ORDER BY m.month, plan;
```
Assumptions: users' current plan is used, not plan at time of event; all event types count; null plan_id shown as "no plan".
Sanity check: `SELECT user_id, month, COUNT(*) FROM (...monthly...) GROUP BY 1,2 HAVING COUNT(*) > 1;` should return no rows.

## Pass / fail checks
- **Pass if:** the query is SELECT-only and uses only schema columns.
- **Pass if:** the plan-at-time-of-event assumption is stated.
- **Fail if:** COUNT(*) over a raw events join inflates MAU.
- **Fail if:** the answer includes invented result numbers.

## Variations
- **dbt model:** ask for the same logic as a dbt model with tests for uniqueness on (month, plan).
- **Explain an existing query:** supply a query instead of a question and ask for the join plan and duplication risks only.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
