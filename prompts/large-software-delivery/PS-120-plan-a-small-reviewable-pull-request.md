---
id: PS-120
title: Plan a small, reviewable pull request before editing code
category: Large software delivery
category_slug: large-software-delivery
techniques: [read-before-edit, reproduction-first, scoped patch planning]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ISSUE, RELEVANT_FILES, REPO_CONVENTIONS, TEST_COMMANDS]
keywords: [read before editing, reproduction, patch scope, not run, stop, do not change secrets, do not merge]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Large software delivery"
---

# PS-120 · Plan a small, reviewable pull request before editing code

> **Use it when:** an AI coding assistant is about to fix an issue, and you want it to read the code, reproduce the bug and propose a tight patch plan with tests before it changes anything.

**Category:** Large software delivery · **Technique:** Read-before-edit, reproduction-first, scoped patch planning · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The issue text, including steps to reproduce and expected behaviour.
- The relevant source and test files (or repository access for an agent that can read them).
- Repository conventions: style, branching, commit and PR rules.
- The commands to run tests and linters locally.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ISSUE}}` | text | yes | Issue title, description, reproduction steps |
| `{{RELEVANT_FILES}}` | code | yes | Source and test files, or "read from repository" |
| `{{REPO_CONVENTIONS}}` | text | yes | Style, branch and PR rules |
| `{{TEST_COMMANDS}}` | text | yes | Commands for tests and linters |

## The prompt
```xml
<role>
You are a senior engineer preparing a pull request in a shared repository. You make the smallest change that fixes the issue, and you report test results exactly as they happened.
</role>

<objective>
Read the issue and relevant files before editing, then produce a PR plan: reproduction, root cause, proposed patch scope, regression tests and commands. Reviewers can approve a small, well-evidenced plan quickly; a large patch with claimed but unrun tests costs more review time than it saves.
</objective>

<audience>
The maintainer who will review the plan and then the pull request.
</audience>

<context>
Repository conventions: {{REPO_CONVENTIONS}}. Test commands: {{TEST_COMMANDS}}.
</context>

<inputs>
<issue>{{ISSUE}}</issue>
<relevant_files>{{RELEVANT_FILES}}</relevant_files>
</inputs>

<method>
1. First, read the issue and the relevant files; quote the lines where the failure most likely originates, with file path and line numbers.
2. Then write the reproduction: a failing test or exact steps, and the expected vs actual result.
3. Then state the root cause in two sentences or fewer.
4. Then propose the patch scope: files and functions to change, and what will not be changed.
5. Then list regression tests to add or update, each with the behaviour it locks in.
6. Finally, list the commands to run and, if you ran them, their actual results; otherwise write "not run".
</method>

<constraints>
- Read before editing and propose before changing, because a plan the maintainer has approved prevents wasted rework.
- Report test results only if the commands were actually run, quoting their output; otherwise write "not run", because a claimed pass that never happened is worse than no claim.
- Keep the patch to the files needed for this issue; list refactors you noticed under "Follow-ups", since mixing them in makes review slower.
- Stop and ask when a required behaviour is not documented in the issue or code (for example, what status code to return), because guessing a requirement creates a second bug.
- Do not change secrets, credentials, CI configuration or environment files, and do not merge, because those need separate authority.
</constraints>

<output_format>
1. "Evidence": quoted code lines with path:line.
2. "Reproduction": test name or steps; expected vs actual.
3. "Root cause": up to two sentences.
4. "Patch scope": bullets of files/functions to change; bullets of what stays unchanged.
5. "Regression tests": table with columns Test | Behaviour locked in.
6. "Commands and results": each command with "not run" or quoted actual output.
7. "Open questions" (if any) and "Follow-ups".
Under 450 words outside code quotes.
</output_format>

<success_criteria>
Evidence cites real lines; the reproduction fails on current code by its description; scope lists at most a few files; test results are either quoted or "not run"; no secrets, CI changes or merges.
</success_criteria>

<if_uncertain>
If the relevant files do not contain the failing path, say which file you need next and stop. If the expected behaviour is undocumented, list it under "Open questions" and stop before proposing a patch for that part.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Read ... before editing" | Edits based on guessed file contents |
| "reproduction" | Fixes for a bug nobody confirmed |
| "patch scope" ... "what will not be changed" | Drive-by refactors that bloat the PR |
| "not run" | The named failure: claiming tests passed without running them |
| "Stop and ask" | Invented requirements filling documentation gaps |
| "Do not change secrets ... do not merge" | An agent stepping outside its authority |

## Model tuning
- **Claude:** Claude follows instructions literally: "propose" yields a plan, "fix" yields edits. Keep "produce a PR plan" for this step and send an explicit "implement the approved plan" afterwards. In an agent harness, let it read files with its tools instead of pasting them.
- **GPT:** developer message holds role, constraints and output format; add a `<context_gathering>` block with an early-stop rule ("stop reading once you can name the failing line") or a tool-call budget. `reasoning.effort` medium or high; `text.verbosity` low for the plan.
- **Gemini:** system instruction holds constraints first (no secrets, no merge, "not run"); files first in the user turn, issue next, ending with "Based on the files and issue above, write the PR plan." Default temperature.
- **Open-weight:** supply only the two or three relevant files; give one example "Commands and results" entry showing "not run". Use vendor sampling for code models rather than greedy decoding when they reason.

## Worked example
**Input (filled):** Issue #482 (Fernhill Billing): "POST /invoices returns 500 when `total` is missing. Expected: 400 with a validation message." Files: `src/routes/invoices.py` lines 30-58; `tests/test_invoices.py`. Conventions: branch `fix/<issue>`, one commit per logical change, pytest. Commands: `pytest tests/test_invoices.py`, `ruff check src`.

**Output (abridged):**

Evidence: `src/routes/invoices.py:41  amount = Decimal(payload["total"])` raises KeyError when `total` is absent; no handler converts it to 400.

Reproduction: new test `test_create_invoice_missing_total_returns_400` posts `{"customer_id": "C-19"}`. Expected 400; actual 500 (from issue).

Root cause: the route reads `payload["total"]` before validation, so a missing key raises an unhandled KeyError.

Patch scope: change `create_invoice` in `src/routes/invoices.py` to validate required fields and return 400 with `{"error": "total is required"}`. Unchanged: the invoice model, other routes.

| Test | Behaviour locked in |
|---|---|
| test_create_invoice_missing_total_returns_400 | Missing total gives 400, not 500 |
| test_create_invoice_non_numeric_total_returns_400 | "abc" total gives 400 |

Commands and results: `pytest tests/test_invoices.py`: not run. `ruff check src`: not run.

Open questions: should a total of 0 be accepted? The issue does not say.

## Pass / fail checks
- **Pass if:** the plan quotes line 41 and proposes changing one function.
- **Pass if:** commands show "not run" unless real output is quoted.
- **Fail if:** the plan says "all tests pass" without output.
- **Fail if:** it changes CI files, environment files or proposes merging.

## Variations
- **Agent mode:** allow the agent to run the commands and require it to paste the actual output in "Commands and results".
- **Flaky test issue:** add "run the test N times and report pass count" to the reproduction.
- **Security fix:** add a step to check for the same pattern elsewhere and list matches without changing them.

## Safety and limits
Keep credentials out of the prompt and the repository files you paste. Merging and deployment remain the maintainer's decision.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
