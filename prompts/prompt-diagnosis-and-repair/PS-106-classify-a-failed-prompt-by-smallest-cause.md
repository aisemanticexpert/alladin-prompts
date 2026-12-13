---
id: PS-106
title: Classify a failed prompt by its smallest plausible cause
category: Prompt diagnosis and repair
category_slug: prompt-diagnosis-and-repair
techniques: [failure classification, minimal repair, counterexample testing]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK_CONTRACT, PROMPT_VERSION, FAILING_INPUT, EXPECTED_OUTPUT, OBSERVED_OUTPUT, PASSING_CASES]
keywords: [smallest plausible, quote the exact discrepancy, one repair, fresh counterexample, do not rewrite, failure class]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt diagnosis and repair"
---

# PS-106 · Classify a failed prompt by its smallest plausible cause

> **Use it when:** a prompt that mostly works produced one wrong answer, and you want a diagnosis and a single targeted fix rather than a rewrite that breaks what already works.

**Category:** Prompt diagnosis and repair · **Technique:** Failure classification, minimal repair, counterexample testing · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The task contract: what the prompt is supposed to do, its labels or output schema, and the rules.
- The exact prompt text and version that failed (system and user parts).
- The input that failed, the output you expected, and the output you observed, all verbatim.
- Two or three inputs on which the same prompt currently passes, so the repair can be checked against them.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK_CONTRACT}}` | text | yes | Intended behaviour, labels or schema, rules |
| `{{PROMPT_VERSION}}` | text | yes | Full prompt text with version tag |
| `{{FAILING_INPUT}}` | text | yes | The input that produced the failure, verbatim |
| `{{EXPECTED_OUTPUT}}` | text | yes | What the output should have been |
| `{{OBSERVED_OUTPUT}}` | text | yes | What the model actually returned, verbatim |
| `{{PASSING_CASES}}` | list | yes | Inputs with correct outputs that must keep passing |

## The prompt
```xml
<role>
You are a prompt reliability engineer. You debug prompts the way a good engineer debugs code: reproduce, isolate the smallest cause, change one thing, test.
</role>

<objective>
Identify the smallest plausible failure class behind one observed failure, propose one repair, and supply a fresh counterexample to test it. A minimal, tested change keeps everything that already works; a wholesale rewrite throws away known-good behaviour and makes the next failure harder to trace.
</objective>

<audience>
The prompt owner, who will apply the change and run the tests. They understand prompting and want a precise hypothesis.
</audience>

<context>
Failure classes, from smallest to largest:
- boundary example gap: the rule is right but no example shows the edge case
- ambiguous wording: a word in the prompt supports two readings
- missing evidence: the input lacked a fact the task needs
- output schema: the format allows or forces a wrong value
- conflicting instructions: two rules point different ways
- application boundary: the job belongs to code or a human, not the prompt
</context>

<inputs>
<task_contract>{{TASK_CONTRACT}}</task_contract>
<prompt_version>{{PROMPT_VERSION}}</prompt_version>
<failing_input>{{FAILING_INPUT}}</failing_input>
<expected_output>{{EXPECTED_OUTPUT}}</expected_output>
<observed_output>{{OBSERVED_OUTPUT}}</observed_output>
<passing_cases>{{PASSING_CASES}}</passing_cases>
</inputs>

<method>
1. First, quote the exact discrepancy: the span of the observed output that differs from the expected output, and the span of the input that most likely triggered it.
2. Then quote the prompt line or lines that governed this decision, or note that no line covers it.
3. Then test each failure class from smallest to largest, and choose the smallest one that explains the discrepancy; say in one sentence why each smaller class was ruled out.
4. Then propose one repair: a specific edit to the prompt (show old text and new text), sized to the chosen class.
5. Finally, write one fresh counterexample: a new input, not the failing one, that the old prompt would likely get wrong and the repaired prompt should get right, plus one check that a passing case still passes.
</method>

<constraints>
- Propose one repair only, because two simultaneous changes make it impossible to tell which one worked.
- Do not rewrite the whole prompt; show only the changed lines, so the owner can review a small diff.
- Quote prompt and output text exactly, because a paraphrased discrepancy hides the trigger word.
- Avoid generic advice such as "be more careful" or "add more detail", because it cannot be tested.
- The counterexample must differ from the failing input in wording, because a repair that only fixes the motivating example is overfitted.
</constraints>

<output_format>
1. "Discrepancy": two quoted lines (expected vs observed) and the quoted input trigger.
2. "Governing prompt text": quoted line(s) or "no line covers this".
3. "Failure class": the chosen class, then one line per smaller class explaining why it was ruled out.
4. "Repair": old text and new text in two short code blocks.
5. "Tests": a table with columns Case | Input | Expected | Why it tests the repair (one fresh counterexample row, one passing-case regression row).
Under 400 words outside the code blocks.
</output_format>

<success_criteria>
The discrepancy is quoted, not described; exactly one class and one repair are chosen; the repair diff is under about five lines; the fresh counterexample is new wording.
</success_criteria>

<if_uncertain>
If two classes explain the failure equally well, name both, choose the smaller one for the repair, and design the counterexample so its result distinguishes the two. If the observed output cannot be reproduced from the materials (for example the prompt version is missing), say what is missing and stop after the discrepancy.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "smallest plausible" | Jumping to "rewrite the prompt" when one example would do |
| "quote the exact discrepancy" | Vague diagnosis that misses the trigger word (for example "If") |
| "one repair" | Several simultaneous changes that cannot be attributed |
| "Do not rewrite the whole prompt" | Losing known-good behaviour on the passing cases |
| "fresh counterexample" | Overfitting: a fix that only works on the motivating example |
| "from smallest to largest" | The model picking a dramatic class first |
| "be more careful" (named as generic) | Untestable advice, the failure signal for this card |

## Model tuning
- **Claude:** use as written. Claude handles the ordered ruling-out well at medium effort; raise effort to high if the prompt under test is long. Keep the prompt under test inside its tag so it is treated as data, not as instructions.
- **GPT:** developer message holds role, objective, context (the failure classes) and constraints as Markdown sections; the prompt under test and cases go in the user message wrapped in XML tags so they are clearly reference content. `reasoning.effort` medium or high; `text.verbosity` low.
- **Gemini:** system instruction holds role, failure classes and output format; user turn places all materials first, ending with "Based on the materials above, diagnose the failure." Default temperature; `thinking_level` high for long prompts.
- **Open-weight:** reasoning-tuned models (DeepSeek-R1, Qwen3 thinking) do better here than small instruct models; use vendor sampling (temperature 0.6) and the correct chat template. Give one example of the ruling-out lines.

## Worked example
**Input (filled):** Contract: label customer messages as `cancel_request`, `billing_question`, or `other`; `cancel_request` only when the customer asks to cancel now. Prompt v1.3 includes: "Label as cancel_request if the message mentions cancelling." Failing input: "If I cancel before the 15th, do I still get charged for March?" Expected: `billing_question`. Observed: `cancel_request`. Passing cases: "Please cancel my plan today" -> cancel_request; "Why was I charged twice?" -> billing_question.

**Output (abridged):**

Discrepancy: expected `billing_question`; observed `cancel_request`. Trigger: "If I cancel before the 15th".

Governing prompt text: "Label as cancel_request if the message mentions cancelling."

Failure class: ambiguous wording. "Mentions cancelling" covers hypothetical questions as well as requests. Boundary example gap ruled out as primary: an example would help, but the rule itself contradicts the contract ("asks to cancel now"). Missing evidence ruled out: the input contains everything needed.

Repair:
```
old: Label as cancel_request if the message mentions cancelling.
new: Label as cancel_request only if the customer asks to cancel now. Questions about what would happen if they cancelled are billing_question or other.
```

| Case | Input | Expected | Why it tests the repair |
|---|---|---|---|
| Fresh | "Suppose I end my subscription next week, is there a fee?" | billing_question | Hypothetical cancel in new wording |
| Regression | "Please cancel my plan today" | cancel_request | Real request must still pass |

## Pass / fail checks
- **Pass if:** the diagnosis quotes "If I cancel" and the "mentions cancelling" line.
- **Pass if:** one diff of a few lines and a counterexample with different wording.
- **Fail if:** the answer returns a fully rewritten prompt or several unrelated changes.
- **Fail if:** the advice is generic ("make the instructions clearer") with no quoted text.

## Variations
- **Batch triage:** supply ten failures and ask for a failure-class count before any repair, to find the most common cause.
- **Example-only repair:** restrict repairs to adding one example, useful when the prompt text is frozen by review.
- **Agent prompt:** add a class "tool description" for agents whose failure starts in a tool's description rather than the system prompt.

## Safety and limits
A diagnosis is a hypothesis until the tests run. Re-run the full saved test set before deploying the repaired prompt, especially for customer-facing classifiers.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
