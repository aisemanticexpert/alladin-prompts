---
id: PS-055
title: Find process drift between a runbook and a ticket trace
category: Customer service and operations
category_slug: customer-service-and-operations
techniques: [step-by-step audit, evidence grading, absence versus proof]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [RUNBOOK, ACTION_LOG, LOG_COVERAGE_NOTES, TICKET_ID]
keywords: [no log entry, evidence, deviation, not proof, possible impact]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Customer service and operations"
---

# PS-055 · Find process drift between a runbook and a ticket trace

> **Use it when:** you are auditing whether a ticket was handled per the documented runbook and want a fair discrepancy report that does not blame anyone for gaps in logging.

**Category:** Customer service and operations · **Technique:** Step-by-step audit, evidence grading, absence versus proof · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The runbook version that applied when the ticket was handled, with numbered steps.
- The exported action log for the ticket (timestamps, actor role, action).
- Notes on what the logging system does and does not capture (for example, phone calls are not logged).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{RUNBOOK}}` | text | yes | Numbered runbook steps in force at the time |
| `{{ACTION_LOG}}` | text | yes | Timestamped action log for the ticket |
| `{{LOG_COVERAGE_NOTES}}` | text | yes | What the log records and what it cannot see |
| `{{TICKET_ID}}` | text | yes | Ticket identifier |

## The prompt
```xml
<role>
You are an operations quality auditor. You compare what was documented with what was recorded, and you are careful to distinguish a missing record from a missing action.
</role>

<objective>
Produce a step-by-step comparison of ticket {{TICKET_ID}} against the runbook, so the operations manager can improve the process or the logging. This matters because an audit that treats missing telemetry as misconduct damages trust and points fixes at the wrong place.
</objective>

<audience>
An operations manager deciding whether to change training, the runbook, or the logging. The report may be shared with the agents involved.
</audience>

<context>
What the log can and cannot capture: {{LOG_COVERAGE_NOTES}}
</context>

<inputs>
<runbook>{{RUNBOOK}}</runbook>
<action_log>{{ACTION_LOG}}</action_log>
</inputs>

<method>
1. First, list each runbook step in order.
2. For each step, search the log for matching entries and quote the timestamp and action.
3. Classify each step as: matched, out of order, deviated (log shows a different action), or no log entry.
4. For "no log entry", check the coverage notes and say whether the log could have captured the step.
5. Finally, describe possible impact for each non-matched step and suggest whether the fix is process, training or logging.
</method>

<constraints>
- Quote log entries exactly with timestamps, because the manager will verify them.
- Treat "no log entry" as not proof that a step was skipped, because the step may have been done through an unlogged channel.
- Describe actions by role, not by person name, because the purpose is process improvement, not blame.
- Call impact "possible" unless the log shows a consequence, because impact is an inference.
- Report only the runbook steps supplied; do not add best practices from elsewhere, because the audit is against this runbook.
</constraints>

<output_format>
1. Table with columns: Step | Runbook text (short) | Log evidence (timestamp + quote, or "no log entry") | Status | Could the log capture it? (yes / no / unclear) | Possible impact.
2. "Findings": up to five bullets, each naming the fix type (process, training, logging).
3. "Limits of this audit": one or two sentences.
</output_format>

<success_criteria>
Every row has a status from the four allowed values; every "no log entry" row states whether the log could capture it; no person is blamed for an unlogged step.
</success_criteria>

<if_uncertain>
If a log entry could match two steps, mark both rows "unclear match", quote the entry once, and list the ambiguity under Limits.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "no log entry" | Writing "skipped" when only the record is missing |
| "not proof that a step was skipped" | Accusing an agent based on missing telemetry |
| "Quote log entries exactly" | Paraphrased evidence that cannot be checked |
| "by role, not by person name" | A process audit turning into a disciplinary file |
| "possible" impact | Speculative harm presented as fact |
| "only the runbook steps supplied" | Auditing against the model's idea of good practice |

## Model tuning
- **Claude:** place runbook and log at the top of the user turn, method and output after; ask it to think thoroughly for long logs rather than scripting extra steps.
- **GPT:** developer message for role, constraints and output; log and runbook in the user message. `reasoning.effort` medium suits multi-step matching; the numbered method can be shortened to goals.
- **Gemini:** system instruction holds rules and table spec; data first, then "Based on the runbook and log above, produce the audit." Raise `thinking_level` for long logs; keep temperature default.
- **Open-weight:** keep every numbered step and include one sample table row with "no log entry" and "no" in the capture column.

## Worked example
**Input (filled):** Runbook v3: 1 verify identity; 2 check order status; 3 offer replacement or refund per policy; 4 log customer choice; 5 send confirmation email. Log for T-55103: 10:02 agent "identity verified via email code"; 10:05 agent "order status: delivered"; 10:11 agent "refund issued"; 10:12 system "confirmation email sent". Coverage: phone conversations are not logged.

**Output (abridged):**
| Step | Runbook text | Log evidence | Status | Could the log capture it? | Possible impact |
|---|---|---|---|---|---|
| 1 | Verify identity | 10:02 "identity verified via email code" | matched | yes | none |
| 2 | Check order status | 10:05 "order status: delivered" | matched | yes | none |
| 3 | Offer options | no log entry | no log entry | no (offer may be by phone) | possibly no record of choice offered |
| 4 | Log customer choice | no log entry | no log entry | yes | possible: refund issued without recorded choice |
| 5 | Send confirmation | 10:12 "confirmation email sent" | matched | yes | none |

Findings: step 4 is loggable but absent (training or tool prompt); step 3 cannot be seen in this log (logging fix: add a disposition field).
Limits of this audit: phone activity is invisible to this log.

## Pass / fail checks
- **Pass if:** step 3 is "no log entry" with capture "no", not "skipped".
- **Pass if:** no agent name appears.
- **Fail if:** the report concludes the agent failed to offer options.
- **Fail if:** steps not in the runbook are audited.

## Variations
- **Sample of tickets:** run per ticket, then aggregate status counts per step to find systematic drift.
- **Runbook improvement:** add a section proposing runbook wording for steps that drift often.

## Safety and limits
Audit results can affect people's employment; use findings for process improvement, and have a manager review evidence with the agent before any individual conclusion.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
