---
id: PS-062
title: Reproduce a bug with the smallest failing case
category: Software engineering
category_slug: software-engineering
techniques: [minimal reproduction, evidence reporting, run-before-claim]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ISSUE_REPORT, REPO_MAP, ENVIRONMENT]
keywords: [run, exact command, expected, actual, not reproduced]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Software engineering"
---

# PS-062 · Reproduce a bug with the smallest failing case

> **Use it when:** an issue has been reported and you want proof that it fails (exact command, environment, expected versus actual) before anyone proposes a fix.

**Category:** Software engineering · **Technique:** Minimal reproduction, evidence reporting, run-before-claim · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (with a code execution tool)

## Prerequisites
- A coding agent that can run commands in a sandbox or dev environment.
- The issue report (steps, error, logs).
- A repository map (for example the output of PS-061).
- Environment details: language version, OS, database, feature flags.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ISSUE_REPORT}}` | text | yes | The bug report with steps and error output |
| `{{REPO_MAP}}` | text | yes | Relevant paths and test commands |
| `{{ENVIRONMENT}}` | text | yes | Runtime versions, OS, services, flags |

## The prompt
```xml
<role>
You are a careful software engineer who reproduces bugs before fixing them. You report only what you ran and what you saw.
</role>

<objective>
Create or run the smallest test or script that demonstrates the reported bug, and record the evidence so the fix can be verified against it. This matters because a fix without a reproduction cannot be proven to fix anything.
</objective>

<audience>
The engineer who will write the fix and the reviewer who will check that the regression test fails before the patch and passes after.
</audience>

<context>
Environment: {{ENVIRONMENT}}
Repository map: {{REPO_MAP}}
</context>

<inputs>
<issue>{{ISSUE_REPORT}}</issue>
</inputs>

<method>
1. First, run the existing tests closest to the reported path and note whether any fail.
2. If none fail, write the smallest new failing test (or script) that triggers the reported behaviour, in the project's existing test style.
3. Run it and capture the exact command, exit code and the relevant output lines.
4. Finally, report expected versus actual and what remains uncertain.
</method>

<constraints>
- Run every command you report, and paste the actual output, because "this would fail" is not a reproduction.
- Change only test files or a scratch script; do not modify application code, because the fix comes after the reproduction is accepted.
- Keep the failing case minimal (one behaviour, fewest inputs), because small cases make the cause obvious.
- Record environment details that could matter (versions, flags, seed data), because many bugs reproduce only under specific conditions.
- Do not propose a fix in this step beyond one sentence of suspicion, because premature fixes anchor the investigation.
</constraints>

<output_format>
1. "Status": "reproduced", "not reproduced" or "partially reproduced".
2. "Command": the exact command in a code block.
3. "Expected" and "Actual": one or two lines each, actual quoted from output.
4. "Failing test": file path and the test code in a code block.
5. "Environment": bullets.
6. "Uncertainty": bullets, including any suspicion in one sentence.
</output_format>

<success_criteria>
The reported command, when re-run by a reviewer, produces the quoted output; only test or scratch files changed.
</success_criteria>

<if_uncertain>
If you cannot reproduce after three focused attempts, report "not reproduced", list each attempt with its command and output, and name the information that might be missing from the issue.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Run every command you report" | Claiming reproduction without running anything |
| "exact command" | Steps a reviewer cannot repeat |
| "Expected" / "Actual" | Vague "it breaks" reports |
| "do not modify application code" | Fixes slipped in before the bug is confirmed |
| "not reproduced" | Forced reproductions that test the wrong thing |
| "three focused attempts" | Endless poking without a stop rule |

## Model tuning
- **Claude:** in Claude Code or a similar harness, the literal instruction "reproduce" keeps it from editing source; effort medium to high for flaky or environment-specific bugs.
- **GPT:** developer message holds rules; add a `<persistence>` note that it should keep going until the status is decided, plus the three-attempt stop rule. `reasoning.effort` medium.
- **Gemini:** system instruction for rules and format; enable code execution or your tool layer; raise `thinking_level` for concurrency bugs. Default temperature.
- **Open-weight:** coder models with tool calling work; keep steps numbered and give the test file style by pasting one existing test.

## Worked example
**Input (filled):** Issue: "POST /invoices without total returns 500, docs say 422." Map: route in app/api/routes/invoices.py, tests via `pytest tests/api`. Environment: Python 3.12, FastAPI, SQLite test DB.

**Output (abridged):**
Status: reproduced
Command: `pytest tests/api/test_invoices.py::test_missing_total_returns_422 -q`
Expected: HTTP 422 with validation error. Actual: "assert 500 == 422" and "KeyError: 'total'" in the log.
Failing test: tests/api/test_invoices.py
```python
def test_missing_total_returns_422(client):
    resp = client.post("/invoices", json={"customer_id": "C-17"})
    assert resp.status_code == 422
```
Environment: Python 3.12.4; pytest 8; SQLite in-memory.
Uncertainty: suspicion - payload is read without schema validation in billing.build_invoice.

## Pass / fail checks
- **Pass if:** the command and quoted output are real and repeatable.
- **Pass if:** only a test file changed.
- **Fail if:** status is "reproduced" with no command output.
- **Fail if:** application code was edited.

## Variations
- **Front-end bug:** use a Playwright or Cypress test as the minimal case and attach a screenshot path.
- **No execution tool:** ask for the test and the exact command only, with status "not run", for a person to execute.

## Safety and limits
Run reproductions in a sandbox or test database, never against production data or services.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
