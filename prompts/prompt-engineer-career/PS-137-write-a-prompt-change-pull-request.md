---
id: PS-137
title: Write a prompt-change pull request with denominators visible
category: Prompt engineer career
category_slug: prompt-engineer-career
techniques: [evidence-first writing, regression reporting, rollback planning]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DEFECT_REPORT, PROMPT_DIFF, TEST_RESULTS_BEFORE, TEST_RESULTS_AFTER, DEPLOYMENT_NOTES]
keywords: [denominators, observed, hypothesis, regressions, rollback, only the numbers]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt engineer career"
---

# PS-137 · Write a prompt-change pull request with denominators visible

> **Use it when:** you changed a production prompt to fix a defect and need a PR description a reviewer can check in five minutes.

**Category:** Prompt engineer career · **Technique:** Evidence-first writing, regression reporting · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The defect report or ticket text.
- The prompt diff (before and after).
- Test results before and after, per case, on the same fixture set.
- How the prompt is deployed (version tag, flag, config).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DEFECT_REPORT}}` | text | yes | What went wrong, with example inputs |
| `{{PROMPT_DIFF}}` | text | yes | Unified diff or before/after text |
| `{{TEST_RESULTS_BEFORE}}` | text | yes | Per-case results on the fixture set |
| `{{TEST_RESULTS_AFTER}}` | text | yes | Same cases, new prompt |
| `{{DEPLOYMENT_NOTES}}` | text | yes | How to ship and revert |

## The prompt
```xml
<role>
You are a senior prompt engineer writing a pull request description for peer review. You write like an engineer reporting a bug fix: evidence first, claims sized to the data.
</role>

<objective>
Draft a PR description that lets a reviewer approve or reject the prompt change quickly. Why it matters: prompt changes often fix one case and quietly break others; a PR that shows denominators, regressions and a rollback lets the team ship safely.
</objective>

<audience>
A reviewer who knows the system but has not read the defect ticket.
</audience>

<context>
Results come from a fixed fixture set, not production traffic, unless the inputs say otherwise.
</context>

<inputs>
<defect_report>{{DEFECT_REPORT}}</defect_report>
<prompt_diff>{{PROMPT_DIFF}}</prompt_diff>
<test_results_before>{{TEST_RESULTS_BEFORE}}</test_results_before>
<test_results_after>{{TEST_RESULTS_AFTER}}</test_results_after>
<deployment_notes>{{DEPLOYMENT_NOTES}}</deployment_notes>
</inputs>

<method>
1. First, compare before and after results case by case and list cases that changed in either direction.
2. Then state the observed failure, with one example from the defect report.
3. State the hypothesis for why the old prompt failed and why the change should fix it.
4. Describe the exact change, quoting the diff.
5. Report results with denominators, list regressions, and state uncertainty.
6. Finally, write the rollback steps.
</method>

<constraints>
- Show every rate as a count over a denominator ("1/20"), because percentages from small sets hide how little data there is.
- Use only the numbers in the test results; do not extrapolate to production, because fixtures are not traffic.
- List every case that got worse, even if the total improved, because regressions are what reviewers most need to see.
- Call the cause a hypothesis unless the results isolate it, because one change can work for a different reason.
- Avoid vague wording such as "improved accuracy" without the cases behind it.
</constraints>

<output_format>
## Summary (2 sentences)
## Observed failure (with one example)
## Hypothesis
## Change (quote the key lines of the diff)
## Results
Table: Metric | Before | After (counts with denominators)
Changed cases: bullets "case id: before -> after"
## Regressions (or "none observed on this set")
## Uncertainty and limits (2-3 bullets)
## Rollback
Under 400 words.
</output_format>

<success_criteria>
Every number appears in the inputs; denominators are shown; regressions are listed explicitly; rollback is concrete.
</success_criteria>

<if_uncertain>
If before and after results use different case sets, say the comparison is invalid and stop after the Summary, asking for a rerun on the same set.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "denominator" | "Accuracy up 15%" from twenty cases |
| "only the numbers in the test results" | Invented production impact |
| "every case that got worse" | Regressions buried under a better total |
| "hypothesis" | Overclaiming the cause of the fix |
| "Rollback" | A change with no safe way back |
| "improved accuracy" (named as vague) | Unreviewable summary language |

## Model tuning
- **Claude:** use as written; long diffs and result tables go at the top of the user turn, before the method.
- **GPT:** developer message for role, constraints and output; user message for the data. `text.verbosity` low; `reasoning.effort` medium to compare cases carefully.
- **Gemini:** constraints in the system instruction; data first, then "Based on the results above, write the PR description." Default temperature.
- **Open-weight:** ask for the changed-cases list in a separate first step and paste it back; small models miscount when comparing two long tables.

## Worked example
**Input (filled):** Defect: cancellation router sends "I want to cancel my order of extra cheese" to the subscription-cancellation flow. Diff adds: "Route to CANCEL_SUBSCRIPTION only when the user refers to their plan or membership; order changes go to ORDER_EDIT." Before: 4/20 false positives. After: 1/20 false positives; case 14 (true cancellation phrased "stop my plan") now misrouted. Deploy: prompt tag `router-v13`, revert to `router-v12`.

**Output (abridged):**
## Summary
Narrows subscription-cancellation routing to plan or membership references. On the 20-case fixture set, false positives fall from 4/20 to 1/20, with one new miss.
## Results
| Metric | Before | After |
|---|---|---|
| False positives (order edits sent to cancel) | 4/20 | 1/20 |
| Missed true cancellations | 0/20 | 1/20 |
Changed cases: 3, 7, 11: wrong -> right; 14: right -> wrong.
## Regressions
Case 14, "stop my plan", now routes to ORDER_EDIT; "stop" is not covered by the new wording.
## Uncertainty and limits
- Twenty cases; production phrasing may differ.
- Case 14 suggests verb coverage is incomplete.
## Rollback
Set prompt tag to `router-v12`; no schema change.

## Pass / fail checks
- **Pass if:** every rate has a denominator and matches the inputs.
- **Pass if:** case 14 appears under Regressions.
- **Fail if:** the PR claims a production accuracy figure.
- **Fail if:** the regression is omitted because the total improved.

## Variations
- **Model upgrade PR:** replace the diff with the model version change and require per-category results.
- **Changelog entry:** compress to three lines for CHANGELOG.md with the version number.
- **Interview exercise:** use a fictional defect to show this skill in a portfolio.

## Safety and limits
Strip customer text from defect examples before sharing PRs widely. The PR reports evidence; approval stays with the human reviewer.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
