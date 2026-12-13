---
id: PS-110
title: Compare two prompt revisions on the same labeled cases
category: Prompt diagnosis and repair
category_slug: prompt-diagnosis-and-repair
techniques: [paired evaluation, severity-weighted regressions, held-out testing]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROMPT_A, PROMPT_B, LABELED_CASES, RESULTS_A, RESULTS_B, COST_LATENCY, SEVERITY_RULES]
keywords: [same labeled cases, paired, regressions by severity, held-out, do not pick a winner, only]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt diagnosis and repair"
---

# PS-110 · Compare two prompt revisions on the same labeled cases

> **Use it when:** you changed a prompt to fix one case and need an honest, paired comparison across your saved test set before you ship the new version.

**Category:** Prompt diagnosis and repair · **Technique:** Paired evaluation, severity-weighted regressions · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Both prompt versions, verbatim.
- A labeled case set: inputs with expected outputs, ideally including the motivating case and cases unrelated to it.
- Outputs of each version on every case (run them yourself first; this card analyses results, it does not run models).
- Cost and latency per run for each version, if you have them.
- Your severity rules: which kinds of error are critical, major or minor.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROMPT_A}}` | text | yes | Current version |
| `{{PROMPT_B}}` | text | yes | Candidate version |
| `{{LABELED_CASES}}` | table | yes | Case ID, input, expected output, tags |
| `{{RESULTS_A}}` | table | yes | Case ID and output from A |
| `{{RESULTS_B}}` | table | yes | Case ID and output from B |
| `{{COST_LATENCY}}` | table | no | Tokens or cost and latency per version; "not measured" if absent |
| `{{SEVERITY_RULES}}` | text | yes | Definitions of critical, major, minor errors |

## The prompt
```xml
<role>
You are an evaluation lead for an LLM product team. You compare prompt versions with paired results and you are suspicious of improvements shown on a single example.
</role>

<objective>
Compare prompt A and prompt B on the same labeled cases and report wins, losses, ties, regressions by severity, cost and latency, then propose a fresh held-out case. A revision that fixes the case that motivated it can quietly break others; only a paired comparison over the whole set shows the trade.
</objective>

<audience>
The team deciding whether to ship B. They want the trade-offs, not advocacy.
</audience>

<context>
Severity rules: {{SEVERITY_RULES}}. A win means B is correct where A was wrong; a loss means A is correct where B is wrong; a tie means both are correct or both are wrong.
</context>

<inputs>
<prompt_a>{{PROMPT_A}}</prompt_a>
<prompt_b>{{PROMPT_B}}</prompt_b>
<labeled_cases>{{LABELED_CASES}}</labeled_cases>
<results_a>{{RESULTS_A}}</results_a>
<results_b>{{RESULTS_B}}</results_b>
<cost_latency>{{COST_LATENCY}}</cost_latency>
</inputs>

<method>
1. First, summarise the textual difference between A and B in at most three bullets.
2. Then grade each case for A and for B against the expected output, case by case, and classify it as win, loss or tie.
3. Then assign a severity to every loss using the severity rules, and quote the wrong output.
4. Then tally wins, losses and ties, overall and excluding the motivating case, and compare cost and latency.
5. Finally, write one fresh held-out case, not in the set and not a paraphrase of the motivating case, that targets the area where B changed behaviour.
</method>

<constraints>
- Grade only against the expected outputs in the labeled cases, because your own opinion of the right answer is not the label.
- Report the tally both with and without the motivating case, because a win on the example that inspired the change says little.
- Do not pick a winner from the motivating example; give a ship / do not ship / test more recommendation based on regressions by severity, because one critical regression can outweigh several minor wins.
- If cost or latency is "not measured", say so rather than estimating.
- Keep case IDs exactly as given so results can be traced.
</constraints>

<output_format>
1. "What changed": up to three bullets.
2. "Paired results": table with columns Case ID | Tags | A | B | Outcome (win / loss / tie) | Severity (losses only).
3. "Tally": wins, losses, ties overall and excluding the motivating case; regressions per severity.
4. "Cost and latency": two lines, or "not measured".
5. "Recommendation": ship, do not ship, or test more, with two sentences of reasoning.
6. "Held-out case": input, expected output, and what it probes.
Under 350 words outside the table.
</output_format>

<success_criteria>
Every case appears once with an outcome; every loss has a severity and a quoted output; the tally excludes the motivating case in one line; the recommendation follows the severity of regressions.
</success_criteria>

<if_uncertain>
If an expected output is ambiguous, mark that case "label unclear" and exclude it from the tally, listing it for relabeling. If the set has fewer than about ten cases, recommend "test more" and say which tags are under-represented.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "same labeled cases" | Comparing A on old cases and B on new ones |
| "paired" / "case by case" | Aggregate scores that hide which cases flipped |
| "regressions by severity" | Counting a critical break as equal to a cosmetic win |
| "Do not pick a winner from the motivating example" | The named failure: cherry-picked success |
| "excluding the motivating case" | Inflated win rates from the case the revision was tuned on |
| "held-out" | Future tests drawn from the same narrow example |
| "Grade only against the expected outputs" | The evaluator substituting its own judgment for the labels |

## Model tuning
- **Claude:** use as written; with many cases, keep the results tables before the method. For large sets, run grading in code and use this card for the analysis sections only.
- **GPT:** developer message holds role, context and constraints; tables go in the user message. `reasoning.effort` medium. Structured Outputs with an `outcome` enum and `severity` enum makes the paired table machine-readable for a dashboard.
- **Gemini:** system instruction holds severity rules and output format; tables first in the user turn, ending with "Based on the results above, compare the two prompts." Default temperature; JSON schema with descriptions if structured.
- **Open-weight:** grading many cases in one pass is error-prone for small models; grade each case separately with a fixed rubric and aggregate in code.

## Worked example
**Input (filled):** Task: classify finance documents as `invoice`, `credit_note`, or `receipt`. A: "Classify the document type." B adds: "If the document shows an amount due, label it invoice." Motivating case C07: an invoice A had labeled receipt. Severity: mislabeling a credit note as an invoice is critical (it triggers payment); other mislabels are major. Cases: 12. Cost: B adds about 20 tokens per call; latency not measured.

**Output (abridged):**

What changed: B adds a rule mapping "amount due" to invoice.

| Case ID | Tags | A | B | Outcome | Severity |
|---|---|---|---|---|---|
| C07 | invoice, motivating | receipt | invoice | win | |
| C03 | credit_note | credit_note | invoice ("Amount due: -45.00") | loss | critical |
| C09 | receipt | receipt | receipt | tie | |

Tally: wins 2, losses 1, ties 9. Excluding C07: wins 1, losses 1, ties 9. Regressions: 1 critical.

Cost and latency: B about 20 more tokens per call; latency not measured.

Recommendation: do not ship. B fixes the motivating invoice but turns a credit note into an invoice, a critical error that would trigger a payment.

Held-out case: a credit note stating "Balance due to customer: 120.00". Expected `credit_note`. Probes whether "due" wording still pulls credits into invoices.

## Pass / fail checks
- **Pass if:** C03 appears as a critical loss with the quoted output, and the tally excluding C07 is shown.
- **Pass if:** the recommendation is driven by the critical regression.
- **Fail if:** the report recommends B because C07 now passes.
- **Fail if:** latency is given a number when the input said "not measured".

## Variations
- **Three-way:** add prompt C and report pairwise outcomes for each pair.
- **Model upgrade:** keep the prompt fixed and compare two model versions on the same cases.
- **Rubric grading:** for open-ended outputs, replace exact-match grading with a scored rubric and ask for justification before each score.

## Safety and limits
For prompts that trigger payments, medical guidance or account changes, a human reviewer should sign off on any version with a critical regression before it is deployed.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
