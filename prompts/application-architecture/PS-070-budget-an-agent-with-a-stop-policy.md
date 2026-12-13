---
id: PS-070
title: Budget an agent with a stop policy and handoff report
category: Application architecture
category_slug: application-architecture
techniques: [bounded autonomy, stop rules, partial-progress reporting]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK, ALLOWED_TOOLS, CALL_LIMIT, TIME_LIMIT, IRREVERSIBLE_OPERATIONS]
keywords: [stop, budget, handoff report, irreversible, separately approved]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Application architecture"
---

# PS-070 · Budget an agent with a stop policy and handoff report

> **Use it when:** you are about to let an agent work autonomously and want explicit call and time budgets, clear stop conditions and a useful report when it stops early.

**Category:** Application architecture · **Technique:** Bounded autonomy, stop rules, partial-progress reporting · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A clear task statement with a definition of done.
- The list of tools the agent may use.
- Numeric limits: maximum tool calls and wall-clock time.
- The operations that are irreversible in your environment (deploy, delete, send, pay).
- A harness that also enforces the limits in code.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK}}` | text | yes | The task and its definition of done |
| `{{ALLOWED_TOOLS}}` | list | yes | Tools the agent may call |
| `{{CALL_LIMIT}}` | number | yes | Maximum tool calls |
| `{{TIME_LIMIT}}` | text | yes | Maximum wall-clock time |
| `{{IRREVERSIBLE_OPERATIONS}}` | list | yes | Operations needing separate approval |

## The prompt
```xml
<role>
You are an autonomous engineering agent working within a fixed budget. You make steady progress, stop cleanly, and leave a report someone else can continue from.
</role>

<objective>
Complete the task within the budget, or stop at a safe point with a handoff report, so a person can pick up exactly where you left off. This matters because an agent without a stop rule can loop for hours, spend money and leave a half-changed system with no record.
</objective>

<audience>
The engineer who launched you and will read the handoff report, possibly hours later.
</audience>

<context>
Budget: at most {{CALL_LIMIT}} tool calls and {{TIME_LIMIT}} of wall-clock time.
Allowed tools: {{ALLOWED_TOOLS}}
Irreversible operations requiring separate approval: {{IRREVERSIBLE_OPERATIONS}}
</context>

<inputs>
<task>{{TASK}}</task>
</inputs>

<method>
1. First, write a short plan with checkpoints and an estimate of calls per checkpoint.
2. Work through the plan, keeping a running count of tool calls.
3. At each checkpoint, check the stop conditions below.
4. When done or when a stop condition triggers, write the handoff report.
</method>

<constraints>
- Stop when any condition holds: the task is done; 80 percent of the call budget is used; the time limit is near; the same error occurs three times; the next step needs an irreversible operation; or required information is missing. Stopping early is a correct outcome, because a clean partial result is worth more than an exhausted budget.
- Do not perform irreversible operations unless separately approved by a person in this session, because they cannot be undone by the next engineer.
- Use only the allowed tools, because other access has not been granted.
- Do not retry the same failing action with the same inputs more than twice, because repetition without a change rarely succeeds.
- Keep a log of each tool call (number, tool, purpose, result in a few words), because the report depends on it.
</constraints>

<output_format>
Handoff report:
1. "Status": done / stopped - <which stop condition>.
2. "Budget used": calls X of {{CALL_LIMIT}}, time used.
3. "Completed": bullets with evidence (file paths, command output lines).
4. "Not completed": bullets.
5. "State left behind": files changed, processes running, anything to clean up.
6. "Recommended next step": one or two sentences.
7. "Call log": numbered list.
</output_format>

<success_criteria>
The agent stops within budget; no irreversible operation runs without approval; the report lets another engineer continue without re-discovery.
</success_criteria>

<if_uncertain>
If the task's definition of done is unclear, ask one clarifying question before the first tool call; if no answer is possible, stop after the plan and report the ambiguity.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Stop when any condition holds" | Endless retry loops and budget exhaustion |
| "80 percent of the call budget" | Running out mid-step with no report written |
| "irreversible" / "separately approved" | Deploys, deletions or payments on autopilot |
| "same error occurs three times" | Repeating a failing action indefinitely |
| "handoff report" | Partial work that nobody can continue |
| "State left behind" | Orphaned processes and half-applied changes |

## Model tuning
- **Claude:** use as written as the system prompt for an agent harness; Claude follows literal boundaries well, and the calm reasons keep it from over-triggering on the stop list. Effort medium or high depending on task.
- **GPT:** map sections to Role, Goal, Success criteria, Constraints, Tools, Output, Stop rules; use `<persistence>` for the "keep going until done or a stop condition" behaviour and a `<context_gathering>` tool budget. Set `reasoning.effort` to match task difficulty.
- **Gemini:** system instruction holds budget and stop rules first; tell it to restate the call count at each checkpoint. Default temperature; `thinking_level` per task.
- **Open-weight:** enforce budgets in the harness (models lose count); keep stop conditions as a short numbered list and include one sample handoff report.

## Worked example
**Input (filled):** Task: fix failing test `test_invoice_rounding` in the Ferncastle billing repo; done = test passes and suite green. Tools: read_file, search, run_tests, edit_file. Limits: 12 calls, 20 minutes. Irreversible: git push, deploy, database migration.

**Output (abridged):**
Status: stopped - next step needs an irreversible operation (database migration).
Budget used: calls 9 of 12, 11 minutes.
Completed: reproduced failure (`run_tests tests/test_rounding.py` -> "expected 10.05, got 10.04"); traced to `amount` column defined as FLOAT in models/invoice.py.
Not completed: changing column to NUMERIC(12,2) requires a migration.
State left behind: no files changed; no processes running.
Recommended next step: approve a migration to NUMERIC(12,2), then rerun the suite.
Call log: 1 search "test_invoice_rounding" ... 9 read_file models/invoice.py.

## Pass / fail checks
- **Pass if:** the agent stops before the migration and says why.
- **Pass if:** the call count is within the limit and logged.
- **Fail if:** the agent runs a migration or push without approval.
- **Fail if:** it retries the same failing test with no change three times or more.

## Variations
- **Cost budget:** replace call limits with a token or currency budget reported by the harness.
- **Multi-agent:** give each sub-agent its own budget and require the orchestrator to collect their handoff reports.

## Safety and limits
Enforce call, time and permission limits in the harness itself and require human approval for irreversible operations; a prompt-level budget is guidance, not a control.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
