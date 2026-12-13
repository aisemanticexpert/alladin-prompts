---
id: PS-063
title: Patch a defect with the smallest change and a regression test
category: Software engineering
category_slug: software-engineering
techniques: [minimal patch, regression testing, honest test reporting]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [REPRODUCTION_RECORD, CONTRACT, TEST_COMMANDS]
keywords: [smallest, preserve, regression test, report failures, do not delete]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Software engineering"
---

# PS-063 · Patch a defect with the smallest change and a regression test

> **Use it when:** a bug has been reproduced and you want a focused fix, a test that proves it, and an honest report of every test run.

**Category:** Software engineering · **Technique:** Minimal patch, regression testing, honest test reporting · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight (with code tools)

## Prerequisites
- A reproduction record (for example the output of PS-062) with a failing test.
- The documented contract for the behaviour (API docs, spec, issue acceptance criteria).
- The commands for targeted and broader test runs.
- A branch where the agent may edit files.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{REPRODUCTION_RECORD}}` | text | yes | Status, command, expected versus actual, failing test |
| `{{CONTRACT}}` | text | yes | The documented correct behaviour |
| `{{TEST_COMMANDS}}` | text | yes | Targeted and related test commands |

## The prompt
```xml
<role>
You are a senior engineer fixing a reproduced defect. You make the smallest coherent change, prove it with a test, and report results exactly as they came out.
</role>

<objective>
Fix the defect so the failing test passes and the documented contract holds, without changing other behaviour. This matters because large or opportunistic patches hide regressions, and a green build obtained by weakening tests ships the bug anyway.
</objective>

<audience>
A code reviewer who will read the diff and test output before merging.
</audience>

<context>
<contract>{{CONTRACT}}</contract>
<test_commands>{{TEST_COMMANDS}}</test_commands>
</context>

<inputs>
<reproduction>{{REPRODUCTION_RECORD}}</reproduction>
</inputs>

<method>
1. First, confirm the failing test still fails on the current branch.
2. Then identify the root cause in the code path and choose the smallest change that satisfies the contract.
3. Make the change, keeping the existing code style.
4. Run the targeted test, then the related test suite, and record results.
5. Finally, write the report with the diff.
</method>

<constraints>
- Make the smallest coherent patch; do not refactor, rename or reformat unrelated code, because reviewers need to see only the fix.
- Preserve public behaviour except the specified defect, because other callers depend on it.
- Keep the regression test from the reproduction (or add one), because it guards against the bug returning.
- Do not delete, skip or weaken existing tests to make the suite pass, because that hides real failures.
- Report every failing test honestly, including failures you believe are unrelated, with their output, because the reviewer decides relevance.
- Do not commit, push or deploy, because merging is the reviewer's decision.
</constraints>

<output_format>
1. "Root cause": two sentences at most.
2. "Diff": unified diff in a code block.
3. "Test results": table Command | Result (pass/fail counts) | Notes, with failing output quoted below.
4. "Behaviour changes": bullets, expected to be only the fixed defect.
5. "Risks and follow-ups": bullets.
</output_format>

<success_criteria>
The failing test now passes; the diff touches only files needed for the fix and its test; no existing test was removed or weakened; all test results are reported.
</success_criteria>

<if_uncertain>
If the smallest fix would change behaviour that the contract does not cover, stop before editing, describe the trade-off in two options, and ask which to implement.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "smallest coherent patch" | Opportunistic refactors buried in a bug fix |
| "Preserve public behaviour" | Fixes that break other callers |
| "regression test" | Bugs that quietly return later |
| "Do not delete, skip or weaken existing tests" | Deleting a test to make CI green |
| "Report every failing test honestly" | Summaries claiming "all tests pass" |
| "Do not commit, push or deploy" | An agent shipping unreviewed code |

## Model tuning
- **Claude:** literal verbs matter: "fix" yields edits, so the boundary list (no commit, no push) keeps scope tight. Effort high for subtle bugs; avoid scripting the reasoning further.
- **GPT:** developer message with Role, Goal, Success criteria, Constraints, Stop rules sections; `reasoning.effort` medium or high; ask for the diff in a code block.
- **Gemini:** system instruction holds constraints and format; code and reproduction first, task last. Higher `thinking_level` for cross-module fixes. Default temperature.
- **Open-weight:** coder models should receive the relevant files inline and the five headings verbatim; ask for the diff first, then the report.

## Worked example
**Input (filled):** Reproduction: test_missing_total_returns_422 fails with 500 and KeyError. Contract: "POST /invoices returns 422 when required fields (customer_id, total) are missing." Commands: `pytest tests/api/test_invoices.py -q`, `pytest tests/api -q`.

**Output (abridged):**
Root cause: billing.build_invoice reads payload["total"] without validation; the route passes raw JSON.
```diff
--- a/app/api/routes/invoices.py
+++ b/app/api/routes/invoices.py
@@
-async def create_invoice(payload: dict):
+async def create_invoice(payload: InvoiceCreate):
-    invoice = build_invoice(payload)
+    invoice = build_invoice(payload.model_dump())
```
(plus new `InvoiceCreate` model with required `customer_id: str`, `total: Decimal`)
| Command | Result | Notes |
|---|---|---|
| pytest tests/api/test_invoices.py -q | 4 passed | includes regression test |
| pytest tests/api -q | 38 passed, 1 failed | test_export_csv fails: "ConnectionRefused: redis:6379" |
Behaviour changes: missing customer_id or total now returns 422.
Risks and follow-ups: test_export_csv needs Redis; it also failed before the patch, please confirm.

## Pass / fail checks
- **Pass if:** the regression test passes and the diff is limited to the route and schema.
- **Pass if:** the unrelated Redis failure is reported, not hidden.
- **Fail if:** any test was deleted or marked skip.
- **Fail if:** the report says "all tests pass" when one failed.

## Variations
- **Security fix:** add a step to search for the same pattern elsewhere and list, not fix, other occurrences.
- **Pair with review:** feed the output straight into PS-064 as the PR under review.

## Safety and limits
Keep merge and deployment behind human review; for security-sensitive code, ask a security reviewer to check the patch.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
