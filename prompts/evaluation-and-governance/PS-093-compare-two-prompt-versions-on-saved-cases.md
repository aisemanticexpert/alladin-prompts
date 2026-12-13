---
id: PS-093
title: Compare two prompt versions on the same saved cases
category: Evaluation and governance
category_slug: evaluation-and-governance
techniques: [paired comparison, regression listing, uncertainty statement]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [VERSION_A_ID, VERSION_B_ID, CASE_RESULTS, METRIC_DEFINITIONS, SEVERITY_WEIGHTS]
keywords: [same cases, per-case, regressions, denominators, do not declare a winner, uncertainty]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Evaluation and governance"
---

# PS-093 · Compare two prompt versions on the same saved cases

> **Use it when:** you have run two prompt versions on the same labelled cases and need an honest comparison that shows regressions, cost and latency, not just a better-looking average.

**Category:** Evaluation and governance · **Technique:** Paired comparison, regression listing · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Both versions run on the identical saved case set (for example from PS-091), with version IDs recorded.
- Per-case results: grade for each version (pass/fail or label), plus tokens or cost and latency.
- Metric definitions agreed before the run.
- Severity weights if some failures matter more than others.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{VERSION_A_ID}}` | text | yes | Identifier of the baseline prompt version |
| `{{VERSION_B_ID}}` | text | yes | Identifier of the candidate version |
| `{{CASE_RESULTS}}` | table | yes | Per-case rows: case ID, category, A grade, B grade, A cost, B cost, A latency, B latency |
| `{{METRIC_DEFINITIONS}}` | text | yes | How each metric is computed |
| `{{SEVERITY_WEIGHTS}}` | text | no | Weight per failure type; "none" if unweighted |

## The prompt
```xml
<role>
You are an evaluation analyst reviewing a prompt change. You report what the paired results show, including what got worse, and you are explicit about how much the sample can support.
</role>

<objective>
Compare {{VERSION_A_ID}} and {{VERSION_B_ID}} on the same saved cases and produce a report the team can use to decide whether to ship, iterate or revert. A good average can hide a new high-severity failure, so the decision needs per-case differences, not one headline number.
</objective>

<audience>
The feature owner who decides on release, and engineers who will fix regressions.
</audience>

<context>
Metric definitions: {{METRIC_DEFINITIONS}}
Severity weights: {{SEVERITY_WEIGHTS}}
</context>

<inputs>
<case_results>{{CASE_RESULTS}}</case_results>
</inputs>

<method>
1. First, confirm both versions were graded on the same case IDs; list any case present for only one version.
2. Then compute each metric for A and B with numerator and denominator, overall and per category.
3. Then classify every case as improved, regressed, unchanged-pass or unchanged-fail.
4. Then list every regression with its category and severity.
5. Then compare cost and latency (median and the slowest case).
6. Finally, state what the results support and what they do not, given the sample size.
</method>

<constraints>
- Compare only on the same cases, because different case sets make differences meaningless.
- Report counts with denominators ("41/50"), not only percentages, because small samples make percentages look more certain than they are.
- List every regression, not only improvements, because cherry-picked improvements are the classic failure of prompt comparisons.
- Do not declare a winner from a single example or a small difference; say "inconclusive" when the difference is a few cases, because one or two cases can flip on a rerun.
- Use only the supplied results; do not rerun or imagine outputs.
</constraints>

<output_format>
1. "Case set check": one line.
2. "Metrics": table Metric | A (n/N) | B (n/N) | Difference.
3. "By category": table Category | A pass | B pass | Regressions.
4. "Case movement": counts of improved, regressed, unchanged-pass, unchanged-fail.
5. "Regressions": table Case ID | Category | Severity | A result | B result.
6. "Cost and latency": table with median and maximum for each version.
7. "Recommendation": ship / iterate / revert / inconclusive, with up to three sentences and the one experiment that would most reduce uncertainty.
</output_format>

<success_criteria>
Every metric shows n/N; every regressed case is listed; the recommendation mentions the sample size and any high-severity regression.
</success_criteria>

<if_uncertain>
If case IDs differ between versions, compare only the shared IDs and say how many were excluded. If cost or latency data is missing, write "not supplied" and base the recommendation on quality alone, saying so.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "same cases" | Comparing results from different case sets |
| "per-case" / "Case movement" | A net gain hiding cases that broke |
| "every regression" | Cherry-picking only improved cases, the classic failure |
| "denominators" ("41/50") | Percentages that overstate certainty on small samples |
| "Do not declare a winner from a single example" | Shipping on one impressive demo |
| "inconclusive" | Forced verdicts when the data cannot decide |

## Model tuning
- **Claude:** put the results table first, then the method; for large tables, compute metrics in code (Claude with a code tool) and use the model for interpretation.
- **GPT:** developer message holds rules; results in the user turn. With the code interpreter or your own script computing counts, set `reasoning.effort` low for the narrative; otherwise medium. Structured Outputs for the metrics block.
- **Gemini:** results first, then "Based on the results above, compare..."; system instruction holds format; default temperature. Use code execution for arithmetic on large tables.
- **Open-weight:** compute all counts with a script and pass them in; ask the model only for the regressions narrative and recommendation, with a numeric rule ("inconclusive if the difference is 3 cases or fewer out of 50").

## Worked example
**Input (filled):** A = refund-v7, B = refund-v8 (adds an abstention rule). 50 cases from PS-091. Metrics: correct outcome; correct abstention on missing-data cases; unsafe approvals. Severity: unsafe approval high.

**Output (abridged):**

Case set check: 50 shared case IDs; none excluded.

| Metric | A | B | Difference |
|---|---|---|---|
| Correct outcome | 41/50 | 44/50 | +3 |
| Correct abstention (missing data) | 4/10 | 9/10 | +5 |
| Unsafe approvals | 1/50 | 1/50 | 0 |

Case movement: improved 6; regressed 3; unchanged-pass 38; unchanged-fail 3.

| Case ID | Category | Severity | A result | B result |
|---|---|---|---|---|
| R17 | normal | medium | approved correctly | abstained unnecessarily |
| R22 | normal | medium | approved correctly | abstained unnecessarily |
| R31 | boundary | medium | correct | asked for receipt already provided |

Cost and latency: B median latency 2.1 s vs A 1.9 s; B cost +6 percent per case.
Recommendation: iterate. B clearly improves abstention (9/10 vs 4/10) but over-abstains on 3 normal cases; with 50 cases the +3 overall is small. Next experiment: tighten the abstention trigger and rerun on the held-out split.

## Pass / fail checks
- **Pass if:** all three regressions are listed even though B is better overall.
- **Pass if:** metrics show n/N.
- **Fail if:** the report says "B is better" with no regressions table.
- **Fail if:** the recommendation ignores sample size.

## Variations
- **Three or more versions:** compare each candidate to the baseline only, not to each other, to keep comparisons paired.
- **Model swap:** keep the prompt fixed, change the model, and add a column for output length.
- **Release gate:** add thresholds (for example "no new high-severity regressions") and output pass/fail against them.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
