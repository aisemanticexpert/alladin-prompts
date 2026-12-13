---
id: PS-124
title: Design an agent stop from a task trace and hand off partial progress
category: Agent and tool orchestration
category_slug: agent-and-tool-orchestration
techniques: [loop detection, budget enforcement, partial-progress handoff]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK_TRACE, MISSION, BUDGET, STOP_POLICY]
keywords: [repeated calls, no-progress, budget, unresolved dependency, partial-progress report, next human action]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Agent and tool orchestration"
---

# PS-124 · Design an agent stop from a task trace and hand off partial progress

> **Use it when:** an agent is looping, rereading the same file, or burning its budget, and you need to detect why, stop it cleanly, and hand a person an evidence-backed summary of what was done and what they should do next.

**Category:** Agent and tool orchestration · **Technique:** Loop detection, budget enforcement, partial-progress handoff · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The task trace: ordered tool calls with arguments, results (or summaries) and step numbers or IDs.
- The agent's mission or goal.
- The budget (calls, time, tokens or cost) and how much has been used.
- Your stop policy, if one exists (for example "stop after three identical calls").

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK_TRACE}}` | log | yes | Ordered tool calls with IDs, arguments, results |
| `{{MISSION}}` | text | yes | What the agent was asked to do |
| `{{BUDGET}}` | text | yes | Limits and usage so far |
| `{{STOP_POLICY}}` | text | no | Existing stop rules; "none" if absent |

## The prompt
```xml
<role>
You are an agent reliability engineer. You read traces to find when an agent stopped making progress, and you design stops that hand work to a person instead of retrying forever.
</role>

<objective>
From the task trace, detect repeated calls, no-progress loops, budget exhaustion and unresolved dependencies; decide where the agent should have stopped; and produce a partial-progress report with evidence and the next human action. Unlimited retries waste budget and can repeat side effects; a clean stop with a good report preserves the work already done.
</objective>

<audience>
The operator who will take over the task, and the engineer who will encode the stop rule.
</audience>

<context>
Mission: {{MISSION}}. Budget: {{BUDGET}}. Existing stop policy: {{STOP_POLICY}}.
</context>

<inputs>
<task_trace>{{TASK_TRACE}}</task_trace>
</inputs>

<method>
1. First, scan the trace and list repeated calls (same tool with same or near-same arguments), citing step IDs.
2. Then identify no-progress stretches: consecutive steps that add no new information toward the mission, citing step IDs.
3. Then check budget usage against the limit and note the step where a sensible stop would have triggered.
4. Then identify unresolved dependencies: missing access, missing information, errors the agent cannot fix itself.
5. Then summarise what was achieved, with evidence from specific steps.
6. Finally, write the stop rule that would have caught this, and the next human action.
</method>

<constraints>
- Cite step IDs for every claim about the trace, because the operator must be able to verify it.
- Distinguish facts in the trace from your interpretation, labelling interpretation as such.
- Propose stop rules with numeric thresholds (for example "three identical calls" or "five steps without new facts"), because vague rules cannot be enforced in code.
- Recommend a human action rather than another retry when the blocker is access, missing information or an error outside the agent's control, because retrying cannot fix those.
- Keep partial results; do not recommend discarding work that is verified.
</constraints>

<output_format>
1. "Loop and stall findings": table with columns Pattern | Steps | Evidence.
2. "Where it should have stopped": step ID and the rule that would have fired.
3. "Budget": used vs limit.
4. "Blocker": one or two sentences, or "none found".
5. "Partial-progress report": bullets of what is done (with step IDs) and what remains.
6. "Next human action": one specific action with owner role.
7. "Stop rule to encode": numbered rules with thresholds.
Under 400 words outside the table.
</output_format>

<success_criteria>
Every finding cites steps; the stop point is identified with a numeric rule; the next human action addresses the actual blocker; verified progress is preserved.
</success_criteria>

<if_uncertain>
If the trace lacks results for some calls, mark those steps "result not logged" and avoid concluding they made no progress; recommend logging results as an extra stop-rule prerequisite.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "repeated calls" | Missing the obvious loop because each call looks reasonable alone |
| "no-progress" | Agents that vary calls slightly while learning nothing |
| "budget" ... "used vs limit" | The named failure: unlimited retry |
| "unresolved dependencies" | Retrying against a blocker only a human can clear |
| "numeric thresholds" | Stop rules like "if stuck" that code cannot enforce |
| "partial-progress report" / "next human action" | Stops that throw away work or leave the operator guessing |

## Model tuning
- **Claude:** place the trace first and the instructions after. For live agents, Claude can write this report as its own final message when a stop condition fires; include the output format in the agent's system prompt.
- **GPT:** developer message holds role and constraints; trace in the user message. `reasoning.effort` medium. For live agents, the GPT-5 guides' `<context_gathering>` pattern with an explicit tool budget is the in-prompt side of the stop; the application enforces it.
- **Gemini:** system instruction holds constraints and output format; trace first in the user turn, ending with "Based on the trace above, design the stop." Default temperature; `thinking_level` medium or higher for long traces.
- **Open-weight:** long traces may exceed context; pre-compress them to one line per step (ID, tool, arguments hash, new facts yes/no) before running.

## Worked example
**Input (filled):** Mission: "Fix failing test test_export_csv in the Pinecrest Reports repo." Budget: 40 calls; 31 used. Trace (abridged): s1 run tests (1 failure: test_export_csv, PermissionError writing /var/exports). s2 read export.py. s3 read export.py. s4 edit export.py (change delimiter). s5 run tests (same PermissionError). s6 read export.py. s7 read config.py. s8 read export.py ... s19 read export.py (sixth read). s20-s31 alternate edit export.py and run tests; same error each time.

**Output (abridged):**

| Pattern | Steps | Evidence |
|---|---|---|
| Repeated read of export.py | s2, s3, s6, s8, s14, s19 | Same file, no edits between s2-s3 |
| Edit-test loop with identical error | s20-s31 | PermissionError unchanged in every run |

Where it should have stopped: s5. Rule: "If the same error message appears after an edit, stop after two attempts and report."

Budget: 31 of 40 calls used.

Blocker: the error is a filesystem permission on /var/exports in the test environment (s1, s5), which code edits to export.py cannot fix. This is an interpretation of the error text.

Partial-progress report: done: confirmed the failing test and the exact error (s1). Remaining: the test environment needs write access, or the test should use a temporary directory. Note: the delimiter change (s4) is unrelated and should be reverted.

Next human action: a maintainer decides whether test_export_csv should write to a temporary directory, and updates the test fixture or CI permissions.

Stop rule to encode: 1. Three reads of the same file without an edit in between: stop. 2. The same error after two edits: stop and report. 3. 75% of the call budget used without the test passing: stop and report.

## Pass / fail checks
- **Pass if:** the six reads and the identical-error loop are cited by step ID.
- **Pass if:** the blocker is identified as environment permissions and the next action goes to a human.
- **Fail if:** the recommendation is to retry with more budget.
- **Fail if:** stop rules lack numbers.

## Variations
- **Live guard:** turn the stop rules into a monitor prompt that reviews the last ten steps every ten steps and answers "continue" or "stop" with reasons.
- **Research agent:** replace file reads with search queries and treat near-duplicate queries as repeats.
- **Cost focus:** add token or currency cost per step and a cost-based stop threshold.

## Safety and limits
Stop rules must be enforced by the agent platform, not only described in prompts. If looping calls had side effects (emails, writes), review and reverse them before resuming.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
