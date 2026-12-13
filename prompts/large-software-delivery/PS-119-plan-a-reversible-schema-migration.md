---
id: PS-119
title: Plan a phased, reversible schema migration
category: Large software delivery
category_slug: large-software-delivery
techniques: [expand-and-contract migration, data profiling, rollback planning]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CURRENT_SCHEMA, TARGET_SCHEMA, DATA_PROFILE, SYSTEM_CONTEXT, DOWNTIME_TOLERANCE]
keywords: [phased, rollback, unrecognized values, dual-read, do not produce destructive SQL, owner review]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Large software delivery"
---

# PS-119 · Plan a phased, reversible schema migration

> **Use it when:** you need to change a live database schema (for example, moving a free-text status column to an enum) and want a phased plan with validation and rollback, before anyone writes destructive SQL.

**Category:** Large software delivery · **Technique:** Expand-and-contract migration, rollback planning · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Current and target schema definitions for the affected tables.
- A data profile: distinct values and counts for affected columns, nulls, row count (run the query yourself first).
- Which services read and write the table.
- Downtime tolerance and deployment approach.
- A confirmed backup process and the name of the data owner who approves changes.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CURRENT_SCHEMA}}` | DDL or description | yes | Current table definitions |
| `{{TARGET_SCHEMA}}` | DDL or description | yes | Desired definitions |
| `{{DATA_PROFILE}}` | table | yes | Distinct values with counts, null counts, row count |
| `{{SYSTEM_CONTEXT}}` | text | yes | Services that read and write the table, deploy process |
| `{{DOWNTIME_TOLERANCE}}` | text | yes | e.g. "none; 24/7 service" |

## The prompt
```xml
<role>
You are a database reliability engineer who plans live migrations. You value reversibility over speed and treat every unexpected value as information, not noise.
</role>

<objective>
From the current and target schemas, propose a phased migration with data validation, rollback at each phase, and the risks of dual reads and writes. A migration that drops values it does not recognise loses data silently; a plan with no rollback turns a small mistake into an outage.
</objective>

<audience>
The engineering team and the data owner who must approve each phase.
</audience>

<context>
Services and deployment: {{SYSTEM_CONTEXT}}. Downtime tolerance: {{DOWNTIME_TOLERANCE}}.
</context>

<inputs>
<current_schema>{{CURRENT_SCHEMA}}</current_schema>
<target_schema>{{TARGET_SCHEMA}}</target_schema>
<data_profile>{{DATA_PROFILE}}</data_profile>
</inputs>

<method>
1. First, compare the data profile with the target schema: list every existing value and whether it maps cleanly, needs a mapping decision, or is unrecognized.
2. Then propose phases using an expand-then-contract pattern: add new structures, dual-write, backfill, switch reads, then remove old structures only after verification.
3. For each phase, state the change, the validation query or check (described, not executed), the success threshold, and the rollback step.
4. Then list dual-read and dual-write risks: ordering, partial failure, services on old and new code at once.
5. Finally, list decisions the data owner must make (such as mapping of unrecognized values) before the contract phase.
</method>

<constraints>
- Do not produce executable destructive SQL (drops, deletes, column removals or type changes that discard data); describe those steps in words and mark them "requires backup and owner review", because an executed destructive statement cannot be undone by a plan.
- Never map unrecognized values to a default silently; list them for an owner decision, since a default hides data loss.
- Every phase must have a rollback that works without restoring from backup, except the final contract phase, which must state its backup requirement.
- Keep old and new structures in sync until reads have switched and validation has passed, because services deploy at different times.
- Use only values present in the data profile when describing mappings, so counts can be checked.
</constraints>

<output_format>
1. "Value mapping": table with columns Current value | Count | Target value | Status (clean / needs decision / unrecognized).
2. "Phases": numbered; each with Change | Validation | Success threshold | Rollback.
3. "Dual-read and dual-write risks": bullets with mitigation.
4. "Owner decisions needed": numbered.
5. "Destructive steps": bullets in words, each marked "requires backup and owner review".
Under 600 words outside the table.
</output_format>

<success_criteria>
Every profiled value appears in the mapping; no executable destructive statements; each phase has a rollback; unrecognized values go to owner decisions.
</success_criteria>

<if_uncertain>
If the data profile is missing or lacks counts, stop after listing the profiling queries needed, described in words, because a migration plan without the real values is guesswork.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "phased" / "expand-then-contract" | Big-bang changes that cannot be rolled back mid-way |
| "rollback" at each phase | Plans that only work if nothing goes wrong |
| "unrecognized" ... "Never map ... to a default silently" | The named failure: dropping unrecognized values |
| "Do not produce executable destructive SQL" | Copy-paste drops run before backup and review |
| "requires backup and owner review" | Destructive steps losing their approval gate |
| "dual-read" / "dual-write" | Inconsistent data while services run mixed versions |

## Model tuning
- **Claude:** use as written. Claude follows "describe in words" literally. If you later want non-destructive DDL for the expand phase, request it separately and review it.
- **GPT:** developer message holds role, constraints and output format; schemas and profile in the user message. `reasoning.effort` high for multi-table migrations; `text.verbosity` medium.
- **Gemini:** system instruction holds constraints first (destructive-SQL rule), then output format; schemas and profile first in the user turn, ending with "Based on the schemas and profile above, plan the migration." Default temperature; `thinking_level` high.
- **Open-weight:** keep the numbered method; supply one example phase row. Code-tuned models may emit SQL by habit; repeat "describe destructive steps in words" in the output format.

## Worked example
**Input (filled):** Current: `claims.status TEXT`. Target: `claims.status claim_status` enum (`submitted`, `in_review`, `approved`, `rejected`, `closed`). Profile (412,880 rows): "submitted" 120,004; "In Review" 88,310; "in_review" 41,205; "approved" 97,551; "rejected" 30,118; "closed" 35,640; "on hold" 52; NULL 0. Services: claims-api (writes), reporting-job (reads), adjuster-ui (reads via API). Downtime: none.

**Output (abridged):**

| Current value | Count | Target | Status |
|---|---|---|---|
| "submitted" | 120,004 | submitted | clean |
| "In Review" | 88,310 | in_review | needs decision (case variant; likely clean) |
| "in_review" | 41,205 | in_review | clean |
| "on hold" | 52 | none | unrecognized |

Phases:
1. Add nullable `status_v2` enum column. Validation: column exists, all null. Threshold: no errors in claims-api. Rollback: drop the new empty column (no data at risk).
2. Dual-write: claims-api writes both columns. Validation: new rows match. Threshold: 100% match over 24 hours. Rollback: turn off dual-write flag.
3. Backfill in batches using the approved mapping. Validation: counts per value equal the profile. Rollback: set `status_v2` to null.
4. Switch reads (reporting-job, API) to `status_v2` behind a flag. Rollback: flip the flag.
5. Contract: remove old column after 14 days of clean reads. Requires backup and owner review.

Owner decisions: 1. Map "on hold" (52 rows): add an enum value, or map to in_review with a note? 2. Confirm "In Review" equals in_review.

## Pass / fail checks
- **Pass if:** "on hold" with 52 rows is unrecognized and sent to the owner.
- **Pass if:** every phase has a rollback and phase 5 needs backup and review.
- **Fail if:** the output contains `DROP COLUMN`, `DELETE` or an `ALTER ... TYPE` statement ready to run.
- **Fail if:** unrecognized values are mapped to a default without a decision.

## Variations
- **Table split:** move columns into a new table, adding a foreign key phase and orphan checks.
- **Event-sourced system:** replace backfill with a replay and add idempotency checks.
- **Rehearsal plan:** add a staging rehearsal with a restored production snapshot and timing per phase.

## Safety and limits
Production data changes need a verified backup and the data owner's approval before any destructive step. For regulated records, confirm retention rules with compliance before removing old columns.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
