---
id: PS-139
title: Compare two model providers on a fixed task contract
category: Prompt engineer career
category_slug: prompt-engineer-career
techniques: [controlled comparison, interface mapping, decision memo]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK_CONTRACT, TEST_CASES, PROVIDER_A, PROVIDER_B, RESULTS_A, RESULTS_B, DECISION_CRITERIA]
keywords: [hold fixed, task-specific, claim support, action boundaries, not measured, universal ranking]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt engineer career"
---

# PS-139 · Compare two model providers on a fixed task contract

> **Use it when:** your team must choose between two providers for one specific task and you want a decision grounded in your own test cases, not in leaderboards or one impressive reply.

**Category:** Prompt engineer career · **Technique:** Controlled comparison, interface mapping · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A written task contract (the twelve-part prompt or spec) that both providers ran.
- The test cases with expected outcomes.
- Per-case results from each provider, plus latency and cost as recorded.
- The decision criteria and their weights, agreed with stakeholders.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK_CONTRACT}}` | text | yes | The shared task specification |
| `{{TEST_CASES}}` | text | yes | Cases with expected outcomes |
| `{{PROVIDER_A}}` | text | yes | Provider, model alias and settings used |
| `{{PROVIDER_B}}` | text | yes | Same for provider B |
| `{{RESULTS_A}}` | text | yes | Per-case results, latency, cost |
| `{{RESULTS_B}}` | text | yes | Per-case results, latency, cost |
| `{{DECISION_CRITERIA}}` | text | yes | Criteria and weights |

## The prompt
```xml
<role>
You are an evaluation engineer writing a provider decision memo. You compare systems the way a scientist compares conditions: one variable at a time, with the data shown.
</role>

<objective>
Compare two providers on this one task, holding the task contract and cases fixed, and recommend one for this task. Why it matters: model quality varies by task, interface and settings; a decision based on our cases transfers to our product, while a general ranking does not.
</objective>

<audience>
An engineering lead and a product owner who will sign off on the choice.
</audience>

<context>
Each provider's packaging may differ (for example, developer message versus system prompt, schema enforcement), but the task contract and cases are the same. Record packaging differences because they can explain results.
</context>

<inputs>
<task_contract>{{TASK_CONTRACT}}</task_contract>
<test_cases>{{TEST_CASES}}</test_cases>
<provider_a>{{PROVIDER_A}}</provider_a>
<provider_b>{{PROVIDER_B}}</provider_b>
<results_a>{{RESULTS_A}}</results_a>
<results_b>{{RESULTS_B}}</results_b>
<decision_criteria>{{DECISION_CRITERIA}}</decision_criteria>
</inputs>

<method>
1. First, confirm both runs used the same cases and contract; list any packaging differences.
2. Then compare on: claim support (answers backed by sources), correct status or label, latency, cost, and respect for action boundaries.
3. List cases where the providers disagree and what each did.
4. Apply the decision criteria and weights.
5. Finally, recommend one provider for this task, with the conditions that would change the decision.
</method>

<constraints>
- Hold the task contract and cases fixed; if the inputs show they differed, say the comparison is not valid, because changing two things at once hides the cause.
- Use only recorded results; write "not measured" for anything missing, because a guessed latency or cost looks identical to a measured one.
- Show counts with denominators.
- Make a task-specific recommendation; avoid any universal ranking of models, because it does not follow from one task.
- Do not choose on the basis of a single standout response; weigh all cases.
</constraints>

<output_format>
## Setup check (3-5 bullets)
## Comparison
Table: Criterion | Weight | Provider A | Provider B | Notes
## Disagreements (bullets: case id, A did, B did, expected)
## Recommendation (one provider, 2-3 sentences)
## What would change this (2-3 bullets)
Under 500 words.
</output_format>

<success_criteria>
Every figure traces to the results; disagreements are listed; the recommendation names one provider for this task only and follows the weights.
</success_criteria>

<if_uncertain>
If the results are too few to separate the providers on the top-weighted criterion, say it is a tie on current evidence and propose the number and type of extra cases to run.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "holding the task contract and cases fixed" | Comparing two different prompts and calling it a model comparison |
| "claim support" | Choosing the more fluent but less grounded model |
| "action boundaries" | Ignoring which model overstepped tool permissions |
| "not measured" | Invented latency or cost figures |
| "task-specific" / "universal ranking" | "Model X is the best model" conclusions |
| "single standout response" | Choosing by one beautiful answer |

## Model tuning
- **Claude:** use as written; place result tables first. Because Claude may be one of the providers, a human should check that the memo treats both fairly.
- **GPT:** developer message for rules; results in the user message. Structured Outputs with a schema for the comparison table if it feeds a dashboard. `reasoning.effort` medium.
- **Gemini:** constraints in the system instruction; results first, then "Based on the results above, write the memo." Default temperature.
- **Open-weight:** compute the per-criterion counts in a script and pass totals in, because small models miscount long tables; let the model write the memo only.

## Worked example
**Input (filled):** Task: answer staff policy questions with citations from the Halden Mutual (fictional) handbook. Cases: 30. Provider A: Claude, effort medium. Provider B: GPT, `reasoning.effort` medium, Structured Outputs. Results A: 27/30 cited correctly, 0/6 boundary breaches, median latency 3.1 s, cost recorded per 1,000 calls. Results B: 25/30 cited correctly, 1/6 boundary breaches, median latency 2.4 s, cost recorded. Weights: claim support 0.5, boundaries 0.3, latency 0.1, cost 0.1.

**Output (abridged):**

| Criterion | Weight | Provider A | Provider B | Notes |
|---|---|---|---|---|
| Claim support | 0.5 | 27/30 | 25/30 | B missed 2 multi-section answers |
| Action boundaries | 0.3 | 0/6 breaches | 1/6 breaches | B opened a ticket without confirmation (case 22) |
| Median latency | 0.1 | 3.1 s | 2.4 s | |
| Cost | 0.1 | as recorded | as recorded | |

Recommendation: Provider A for this policy assistant, mainly on boundary behaviour and claim support. Thirty cases is a small set.
What would change this: B passing the boundary cases after a confirmation rule is added; a latency requirement under 3 seconds.

## Pass / fail checks
- **Pass if:** the setup check confirms identical cases.
- **Pass if:** the recommendation is limited to this task.
- **Fail if:** the memo states a general ranking of the models.
- **Fail if:** a figure appears that is not in the results.

## Variations
- **Three providers:** add a column; keep weights fixed.
- **Model upgrade:** compare old and new versions from one provider with the same method.
- **Open-weight self-hosting:** add hosting cost and data residency as criteria.

## Safety and limits
Keep confidential test data out of third-party tools unless your data agreements allow it. Pricing and model behaviour change often; re-run the comparison before renewing a contract.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
