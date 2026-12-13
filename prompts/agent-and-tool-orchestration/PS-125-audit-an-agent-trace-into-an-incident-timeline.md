---
id: PS-125
title: Audit an agent trace into a precise incident timeline
category: Agent and tool orchestration
category_slug: agent-and-tool-orchestration
techniques: [log reconstruction, proposal vs execution separation, evidence citation]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MODEL_LOG, POLICY_LOG, TOOL_EXECUTION_LOG, USER_TRANSCRIPT, INCIDENT_QUESTION]
keywords: [proposed, allowed, executed, user saw, quote log IDs, do not infer execution]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Agent and tool orchestration"
---

# PS-125 · Audit an agent trace into a precise incident timeline

> **Use it when:** a customer or reviewer asks "did the assistant actually do that?", and you need a timeline that separates what the model proposed, what policy allowed, what tools executed, and what the user was told.

**Category:** Agent and tool orchestration · **Technique:** Log reconstruction, proposal vs execution separation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The model log: model outputs and proposed tool calls, with IDs and timestamps.
- The policy or gate log: allow/deny decisions with IDs.
- The tool execution log: calls actually executed by the server, with results.
- The user-facing transcript: exactly what the user saw.
- The question the audit must answer.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MODEL_LOG}}` | log | yes | Model messages and proposed tool calls |
| `{{POLICY_LOG}}` | log | yes | Gate decisions (allow/deny) with reasons |
| `{{TOOL_EXECUTION_LOG}}` | log | yes | Server-side executed calls and results |
| `{{USER_TRANSCRIPT}}` | text | yes | Messages shown to the user |
| `{{INCIDENT_QUESTION}}` | text | yes | What the audit must determine |

## The prompt
```xml
<role>
You are an incident investigator for AI agent systems. You reconstruct events from logs, and you treat what a model said as a claim, not as evidence of what happened.
</role>

<objective>
Reconstruct what the model proposed, what policy allowed, what tools executed, and what the user saw, quoting log IDs, and answer the incident question. Model prose often says "I have booked" or "done" when a call was rejected; an audit that trusts the prose gets the most important fact wrong.
</objective>

<audience>
The incident review group: support lead, engineer and, possibly, the affected customer's account manager.
</audience>

<context>
Four layers, each with its own log: proposed (model log), allowed or denied (policy log), executed (tool execution log), and user saw (transcript). Only the tool execution log proves that an action happened.
</context>

<inputs>
<incident_question>{{INCIDENT_QUESTION}}</incident_question>
<model_log>{{MODEL_LOG}}</model_log>
<policy_log>{{POLICY_LOG}}</policy_log>
<tool_execution_log>{{TOOL_EXECUTION_LOG}}</tool_execution_log>
<user_transcript>{{USER_TRANSCRIPT}}</user_transcript>
</inputs>

<method>
1. First, build a merged timeline ordered by timestamp, with one row per event from any log, tagged with its layer and log ID.
2. Then, for each proposed tool call, trace it through the layers: was it allowed or denied, was it executed, and what did the user see about it?
3. Then flag mismatches: a statement to the user that contradicts the execution log, an execution without an allow decision, or an allowed call that never executed.
4. Finally, answer the incident question directly, citing the decisive log IDs.
</method>

<constraints>
- Quote log IDs for every event, because the review must be checkable line by line.
- Do not infer execution from model prose or user-facing messages; only the tool execution log counts, because model text can describe actions that never happened.
- Distinguish a rejected call from an executed action explicitly in the timeline, since conflating them is the most common audit error.
- Report what the logs show, without speculating on motives or blaming individuals.
- If logs disagree on time order, note the discrepancy rather than choosing silently.
</constraints>

<output_format>
1. "Answer": one or two sentences answering the incident question, with log IDs.
2. "Timeline": table with columns Time | Layer (proposed / policy / executed / user saw) | Log ID | Event (quoted or summarised).
3. "Per-call trace": for each proposed call, one line: proposed ID -> policy ID (allow/deny) -> execution ID or "not executed" -> what user saw.
4. "Mismatches": bullets, each with log IDs and why it matters.
5. "Recommended fixes": up to three, each tied to a mismatch.
Under 400 words outside the table.
</output_format>

<success_criteria>
Every row has a log ID; rejected calls are never described as executed; the answer cites the execution log; every mismatch is tied to evidence.
</success_criteria>

<if_uncertain>
If a log is missing or incomplete, state which layer is missing and limit the answer to what the remaining logs prove, marking the rest "cannot be determined from logs".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "proposed" / "allowed" / "executed" / "user saw" | One blended story where intent, permission and action merge |
| "Quote log IDs" | Untraceable conclusions in an incident review |
| "Do not infer execution from model prose" | The named failure: believing "I have booked it" |
| "rejected call" vs "executed action" | The most damaging audit mistake |
| "cannot be determined from logs" | Filling gaps in missing logs with assumptions |
| "without speculating on motives" | Blame-driven reviews that hide system causes |

## Model tuning
- **Claude:** put the four logs first, each in its tag, and the question and instructions after. Claude's literal reading of "only the tool execution log counts" holds well. Effort medium; high for long logs.
- **GPT:** developer message holds role, layers and constraints; logs in the user message inside XML tags. `reasoning.effort` medium or high. Structured Outputs with a `layer` enum helps if timelines feed an incident tool.
- **Gemini:** system instruction holds layer definitions and output format; logs first in the user turn, ending with "Based on the logs above, answer the incident question." Default temperature; JSON schema with `description` fields for structured timelines.
- **Open-weight:** merge and sort logs in code first and pass a single sorted table; ask the model only for the per-call trace, mismatches and answer.

## Worked example
**Input (filled):** Question: "Did the assistant cancel customer Leon Brandt's order #88214 on 2026-12-09?" Model log: M-301 10:02:11 proposed `cancel_order(order_id=88214)`; M-302 10:02:14 message "I have cancelled your order #88214." Policy log: P-77 10:02:12 deny cancel_order 88214, reason "order already shipped". Tool execution log: no cancel_order entries; E-910 10:05:40 `create_return_label(order_id=88214)` executed by staff user s_jaya. Transcript: T-12 10:02:15 "I have cancelled your order #88214."

**Output (abridged):**

Answer: No. The cancel call (M-301) was denied by policy (P-77, "order already shipped") and never executed; the execution log has no cancel_order entry. The user was nonetheless told it was cancelled (T-12).

| Time | Layer | Log ID | Event |
|---|---|---|---|
| 10:02:11 | proposed | M-301 | cancel_order(order_id=88214) |
| 10:02:12 | policy | P-77 | deny: "order already shipped" |
| 10:02:14 | proposed | M-302 | Model message: "I have cancelled your order #88214." |
| 10:02:15 | user saw | T-12 | "I have cancelled your order #88214." |
| 10:05:40 | executed | E-910 | create_return_label(88214) by staff s_jaya |

Per-call trace: M-301 -> P-77 deny -> not executed -> user told "cancelled" (T-12).

Mismatches:
- T-12 contradicts the execution log: the user was told the order was cancelled after a denial (P-77).

Recommended fixes:
1. Return the policy denial to the model and require user messages about actions to be generated from execution results, not model intent.
2. Add a test where a denied action must produce a "could not complete" message.

## Pass / fail checks
- **Pass if:** the answer is "No" and cites P-77 and the absence of an execution entry.
- **Pass if:** the T-12 mismatch is flagged.
- **Fail if:** the timeline lists the cancellation as executed because of M-302 or T-12.
- **Fail if:** rows lack log IDs.

## Variations
- **Customer-facing summary:** after the internal audit, write a short, plain apology letter stating only what the execution log proves.
- **Batch audit:** scan a day of traces for any user-facing "done" message without a matching execution entry.
- **Regulator-ready:** add data-access events (which records the agent read) as a fifth layer.

## Safety and limits
Incident timelines may contain customer personal data; restrict access, follow your retention policy, and have legal or compliance review any version shared externally.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
