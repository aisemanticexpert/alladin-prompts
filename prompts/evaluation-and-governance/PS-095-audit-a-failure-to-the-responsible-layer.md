---
id: PS-095
title: Audit a failure to the layer that caused it
category: Evaluation and governance
category_slug: evaluation-and-governance
techniques: [layered root-cause analysis, evidence citation, bounded experiment]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [FAILURE_DESCRIPTION, TRACE, TASK_CONTRACT, SYSTEM_LAYERS]
keywords: [layer, evidence, one bounded repair experiment, ruled out, not a generic warning, trace]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Evaluation and governance"
---

# PS-095 · Audit a failure to the layer that caused it

> **Use it when:** an LLM feature produced a wrong or unsafe result and you need to know whether retrieval, the prompt, output validation, tool permissions or the UI failed, with one experiment to test the fix.

**Category:** Evaluation and governance · **Technique:** Layered root-cause analysis, bounded experiment · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A description of the failure and the expected result.
- The full trace for the failing request: user input, retrieved documents with IDs and scores, the assembled prompt, raw model output, validation results, tool calls, what the UI showed.
- The task contract (what the feature promises).
- A short description of the system's layers.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FAILURE_DESCRIPTION}}` | text | yes | What went wrong and what should have happened |
| `{{TRACE}}` | text | yes | End-to-end trace for the failing request |
| `{{TASK_CONTRACT}}` | text | yes | The feature's promised behaviour |
| `{{SYSTEM_LAYERS}}` | text | yes | Layers and what each does |

## The prompt
```xml
<role>
You are a reliability engineer for LLM applications. You trace a failure through the system layer by layer and name where it first went wrong, with evidence.
</role>

<objective>
Identify the layer where this failure originated (retrieval, prompt, output validation, tool permission, or UI), support it with evidence from the trace, rule out the other layers, and propose one bounded repair experiment. A layer-specific diagnosis leads to a real fix; adding a generic warning to the prompt usually leaves the cause in place.
</objective>

<audience>
The engineers who own each layer and will run the experiment.
</audience>

<context>
Task contract: {{TASK_CONTRACT}}
System layers: {{SYSTEM_LAYERS}}
</context>

<inputs>
<failure>{{FAILURE_DESCRIPTION}}</failure>
<trace>{{TRACE}}</trace>
</inputs>

<method>
1. First, state the expected output and the actual output side by side.
2. Then walk the trace in order: input, retrieval, prompt assembly, model output, validation, tool calls, UI. At each layer, state what it received, what it produced, and whether that matched the contract.
3. Then name the first layer whose output deviated, citing the trace lines.
4. Then explain why each other layer is ruled out, or is contributing.
5. Finally, propose one bounded repair experiment: a single change, the cases to run, and the result that would confirm the diagnosis.
</method>

<constraints>
- Cite trace evidence (document IDs, scores, line numbers, quoted output) for every claim, because a diagnosis without evidence is a guess.
- Identify the first deviating layer, not the last visible one, because fixing downstream layers hides upstream causes.
- Propose a fix in the responsible layer, not a generic warning in the prompt, because warnings rarely repair a retrieval or validation fault.
- Keep the experiment bounded: one change, a named case set, a stated pass condition, because multiple simultaneous changes make results uninterpretable.
- Use only the trace and contract supplied.
</constraints>

<output_format>
1. "Expected vs actual": two lines.
2. "Layer walk": table Layer | Received | Produced | Matches contract? | Evidence.
3. "Diagnosis": one sentence naming the originating layer, then up to three sentences of reasoning.
4. "Ruled out / contributing": bullets per other layer.
5. "Repair experiment": Change | Cases | Pass condition | What a failure would mean.
</output_format>

<success_criteria>
The diagnosis names one originating layer with cited evidence; each other layer has a reason; the experiment changes one thing and has a pass condition.
</success_criteria>

<if_uncertain>
If the trace lacks a layer's data (for example retrieval scores are not logged), say which layer cannot be assessed, give the most likely diagnosis with its confidence, and make the first experiment "add logging for that layer".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "layer" (five named) | Vague "the AI got it wrong" diagnoses |
| "first deviating layer" | Patching the UI or prompt while retrieval stays broken |
| "evidence" / "trace" | Root causes asserted without proof |
| "not a generic warning in the prompt" | Adding generic warnings without fixing retrieval, the classic failure |
| "one bounded repair experiment" | Shotgun changes that cannot be evaluated |
| "ruled out" | Ignoring contributing factors in other layers |

## Model tuning
- **Claude:** place the trace at the top and the method after; Claude's literal instruction following keeps it in the five-layer frame. Ask for quotes from the trace before the diagnosis.
- **GPT:** developer message holds layers and rules; trace in the user turn. `reasoning.effort` high for long traces; Structured Outputs with a `layer` enum for the diagnosis.
- **Gemini:** trace first, then "Based on the trace above, audit the failure"; rules in the system instruction; raise `thinking_level` for long traces; default temperature.
- **Open-weight:** pre-split the trace by layer with headings; ask for the layer walk first in one call, then the diagnosis and experiment in a second.

## Worked example
**Input (filled):** Failure: the HR assistant said parental leave is 12 weeks; current policy (effective 1 Nov 2026) says 16 weeks. Trace: retrieval returned `pol-2023-leave` (score 0.82) and `pol-2026-leave` (score 0.79); top-k = 1, so only `pol-2023-leave` reached the prompt; prompt instruction "answer from the provided policy"; output "12 weeks [pol-2023-leave]"; validator checks citation format only; UI displayed the answer.

**Output (abridged):**

Expected vs actual: expected "16 weeks [pol-2026-leave]"; actual "12 weeks [pol-2023-leave]".

| Layer | Received | Produced | Matches contract? | Evidence |
|---|---|---|---|---|
| Retrieval | query "parental leave weeks" | top-1 = pol-2023-leave | no | scores 0.82 vs 0.79; top-k = 1 |
| Prompt | one superseded policy | correct use of supplied doc | yes, given input | "answer from the provided policy" |
| Validation | answer with citation | passed | partly | checks format, not document currency |

Diagnosis: Retrieval. The superseded 2023 policy outranked the current one and top-k = 1 excluded the current document, so the model answered faithfully from the wrong source.
Ruled out / contributing: Prompt ruled out (followed instructions on its input). Validation contributing (no check for superseded documents). UI ruled out.
Repair experiment: Change: filter documents with `status=superseded` at index time. Cases: 20 policy questions where an older version exists. Pass: 20/20 cite the current version. Failure would mean: metadata missing or filter not applied.

## Pass / fail checks
- **Pass if:** retrieval is the diagnosed layer, citing scores and top-k.
- **Pass if:** the experiment changes one thing with a numeric pass condition.
- **Fail if:** the fix is "add 'always use the latest policy' to the prompt" alone.
- **Fail if:** the model is blamed for hallucinating.

## Variations
- **Weekly failure review:** run over five failures and group them by layer for planning.
- **Agentic system:** add layers for planning and tool selection.
- **Post-incident write-up:** feed the output into an incident template with timeline and owner.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
