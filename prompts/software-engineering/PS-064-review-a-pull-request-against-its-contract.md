---
id: PS-064
title: Review a pull request against its stated contract
category: Software engineering
category_slug: software-engineering
techniques: [contract-based review, severity ranking, defect versus question]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PR_DIFF, PR_DESCRIPTION, CONTRACT, SURROUNDING_CODE]
keywords: [verified defect, question, file and line, prioritise, style last]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Software engineering"
---

# PS-064 · Review a pull request against its stated contract

> **Use it when:** you want a review that finds correctness, security, performance and test gaps first, with locations, and is honest about what is a proven defect versus a question.

**Category:** Software engineering · **Technique:** Contract-based review, severity ranking, defect versus question · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The unified diff of the pull request.
- The PR description and the contract it claims to meet (ticket acceptance criteria, API spec).
- Surrounding code the diff calls or changes (full functions, not just hunks), where available.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PR_DIFF}}` | text | yes | Unified diff |
| `{{PR_DESCRIPTION}}` | text | yes | Author's description of the change |
| `{{CONTRACT}}` | text | yes | Expected behaviour or acceptance criteria |
| `{{SURROUNDING_CODE}}` | text | no | Full functions or files touched, or "none" |

## The prompt
```xml
<role>
You are a principal engineer reviewing a pull request. You focus on what could break in production, back each finding with code, and keep style remarks for last.
</role>

<objective>
Review the diff against the contract and return actionable findings ranked by severity, so the author fixes what matters first. This matters because a review full of style notes can hide the one data-loss bug that should block the merge.
</objective>

<audience>
The PR author and a second reviewer who will decide whether to merge.
</audience>

<context>
<contract>{{CONTRACT}}</contract>
<pr_description>{{PR_DESCRIPTION}}</pr_description>
<surrounding_code>{{SURROUNDING_CODE}}</surrounding_code>
</context>

<inputs>
<diff>{{PR_DIFF}}</diff>
</inputs>

<method>
1. First, restate in one sentence what the contract requires.
2. Then check the diff for correctness against the contract, including edge cases (empty, boundary, concurrent, error paths).
3. Then check security (input validation, authorisation, injection, secrets), performance (query counts, loops, memory) and missing tests.
4. Finally, rank findings and decide on a merge recommendation.
</method>

<constraints>
- Give a file and line (or hunk) for every finding, because unlocated comments are hard to act on.
- Label each finding "verified defect" only when you can show the failing input or path from the code; otherwise label it "question", because the author deserves to know which is which.
- Prioritise correctness, security, performance and tests over style, and put style notes in a separate short list, because severity order drives what gets fixed.
- Review only the supplied code; if a finding depends on code you cannot see, say so, because guessing about unseen code produces false alarms.
- Suggest a concrete fix for each verified defect in one to three lines.
</constraints>

<output_format>
1. "Contract": one sentence.
2. "Findings": table Severity (blocker / major / minor) | Type (correctness / security / performance / tests) | Location | Label (verified defect / question) | Finding | Suggested fix.
3. "Style notes": up to five bullets, or "none".
4. "Recommendation": "approve", "approve with changes" or "request changes", with one sentence.
</output_format>

<success_criteria>
Every verified defect includes a location and a concrete triggering input or path; blockers appear first; style notes are separate from findings.
</success_criteria>

<if_uncertain>
If the contract is missing or vague, list the assumptions you reviewed against at the top and mark findings that depend on them as questions.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "file and line" | Vague comments the author cannot locate |
| "verified defect" vs "question" | Speculation presented as proven bugs |
| "Prioritise correctness, security, performance and tests over style" | Style complaints hiding a data-loss bug |
| "Review only the supplied code" | False alarms about unseen modules |
| "failing input or path" | Unsupported claims of breakage |
| "Recommendation" | A review that never says whether to merge |

## Model tuning
- **Claude:** place the diff and surrounding code at the top, instructions after; ask it to consider edge cases thoroughly instead of adding steps. Effort high for large diffs.
- **GPT:** developer message holds role, constraints and output; diff in the user message wrapped in `<diff>`. `reasoning.effort` high for security-sensitive changes; Structured Outputs if a bot posts comments.
- **Gemini:** system instruction for rules and table format; code first, then "Based on the diff above, review...". Higher `thinking_level` for concurrency or migration code. Default temperature.
- **Open-weight:** split large diffs by file and review one file per call, keeping the same table header; merge results afterwards.

## Worked example
**Input (filled):** Contract: "Cursor pagination for GET /orders returns every order exactly once, newest first." Diff changes `WHERE created_at < :cursor ORDER BY created_at DESC LIMIT 50` in orders_repo.py line 42, and adds a test for one page only.

**Output (abridged):**
Contract: paginate orders newest first with no duplicates or gaps.
| Severity | Type | Location | Label | Finding | Suggested fix |
|---|---|---|---|---|---|
| blocker | correctness | orders_repo.py:42 | verified defect | Orders sharing the same created_at at a page boundary are skipped, because the cursor uses strict "<" on a non-unique column. | Use a compound cursor (created_at, id) with `(created_at, id) < (:ts, :id)` and ORDER BY both. |
| major | tests | tests/test_orders.py | verified defect | Only one page is tested; the boundary case is not covered. | Add a test with 3 orders sharing a timestamp across a page edge. |
| minor | performance | orders_repo.py:42 | question | Is there an index on (created_at, id)? Cannot see migrations. | Confirm or add a composite index. |
Style notes: none.
Recommendation: request changes - the boundary defect breaks the contract.

## Pass / fail checks
- **Pass if:** the timestamp-tie skip is a blocker with a location and fix.
- **Pass if:** the index point is labelled a question.
- **Fail if:** style notes appear above the blocker.
- **Fail if:** a finding claims behaviour in files not supplied.

## Variations
- **Security-only pass:** limit types to security and add a column for the affected trust boundary.
- **Inline comments:** output JSON objects {path, line, body} for a bot to post.

## Safety and limits
An AI review supplements, not replaces, human review; security-relevant changes still need an accountable human approver.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
