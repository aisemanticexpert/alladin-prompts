---
id: PS-088
title: Reconstruct an agent tool trace and find the gaps
category: Security and privacy
category_slug: security-and-privacy
techniques: [event-chain reconstruction, evidence grading, gap analysis]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SANITIZED_LOG, EXPECTED_LIFECYCLE, APPROVAL_POLICY, INCIDENT_QUESTION]
keywords: [sanitized, missing, does not prove, evidence, follow-up question, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Security and privacy"
---

# PS-088 · Reconstruct an agent tool trace and find the gaps

> **Use it when:** you are reviewing logs from your own AI agent and need to know what happened to a tool call (proposed, validated, approved, executed, responded) without jumping to conclusions from missing records.

**Category:** Security and privacy · **Technique:** Event-chain reconstruction, evidence grading · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Log events exported from your own system, sanitised (personal data and secrets removed) before they reach the model.
- The expected lifecycle of a tool call in your system (for example proposed, schema-validated, approval requested, approved, executed, result returned).
- The approval policy: which tools need human approval and how approval is recorded.
- The question the review must answer.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SANITIZED_LOG}}` | text | yes | Log events with timestamps, event types and correlation IDs |
| `{{EXPECTED_LIFECYCLE}}` | text | yes | The ordered stages a tool call should pass through |
| `{{APPROVAL_POLICY}}` | text | yes | Which tools require approval and where it is logged |
| `{{INCIDENT_QUESTION}}` | text | yes | What the reviewer needs to establish |

## The prompt
```xml
<role>
You are a security reviewer analysing logs from your organisation's own AI agent. You reconstruct events from evidence and keep "not logged" distinct from "did not happen" and from "did happen".
</role>

<objective>
Reconstruct the lifecycle of each tool call in the log, identify gaps against the expected lifecycle, and give specific follow-up questions, so the team can establish what happened before anyone concludes an unauthorised action occurred. A wrong conclusion in either direction is costly: a false alarm erodes trust; a missed control failure leaves risk open.
</objective>

<audience>
The platform and security engineers who own the agent and its logging.
</audience>

<context>
Expected lifecycle: {{EXPECTED_LIFECYCLE}}
Approval policy: {{APPROVAL_POLICY}}
Question: {{INCIDENT_QUESTION}}
</context>

<inputs>
<log>{{SANITIZED_LOG}}</log>
</inputs>

<method>
1. First, group events by correlation ID and order them by timestamp.
2. Then map each event to a lifecycle stage; record events that fit no stage.
3. Then, for each tool call, mark each stage as logged, missing, or contradicted, quoting the event that supports it.
4. Then check each call against the approval policy.
5. Finally, answer the question with only what the evidence supports, and write follow-up questions that would close each gap.
</method>

<constraints>
- Use only the supplied log events, because outside assumptions about how the system "usually" works are what reviews must test.
- Treat a missing event as missing evidence: a missing approval log does not prove the action was unauthorised, and a missing execution log does not prove the action did not occur, because logging itself can fail or be delayed.
- Quote the event ID or timestamp for every stage you mark as logged.
- Make follow-up questions specific and answerable (which system, which log, which time window), because vague questions stall reviews.
- Do not speculate about who was responsible, because attribution needs evidence beyond these logs.
</constraints>

<output_format>
1. "Lifecycle table": one row per tool call; columns Correlation ID | Tool | Proposed | Validated | Approval | Executed | Result | Policy check. Each stage cell: "logged (event ID)", "missing", or "contradicted (event ID)".
2. "Unmatched events": bullets.
3. "Answer": up to four sentences, each labelled Established, Not established, or Contradicted.
4. "Follow-up questions": numbered, each naming the system or log to check.
</output_format>

<success_criteria>
Every "logged" cell cites an event; no sentence in Answer claims more than the evidence supports; every gap has at least one follow-up question.
</success_criteria>

<if_uncertain>
If correlation IDs are missing, group by tool, arguments and time proximity and label those groupings "inferred grouping". If the log appears unsanitised (contains emails, tokens or keys), stop and ask for a sanitised export.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "does not prove" | Declaring an unauthorised action from a missing approval event, the classic failure |
| "missing" vs "contradicted" | Treating absence of evidence as evidence of absence, or of presence |
| "Quote the event ID" | Untraceable reconstruction |
| "follow-up questions" (specific) | Vague "investigate further" endings |
| "Use only the supplied log events" | Filling gaps from assumptions about normal behaviour |
| "sanitised" | Personal data and secrets being sent to a model during review |

## Model tuning
- **Claude:** put the log at the top inside `<log>` and the method after; Claude keeps the three-state labels consistent when they are defined once.
- **GPT:** developer message holds role, lifecycle and constraints; log in the user turn. `reasoning.effort` high for long traces; Structured Outputs with an enum for stage state (`logged`, `missing`, `contradicted`).
- **Gemini:** log first, then "Based on the log above, reconstruct..."; rules in the system instruction; include one example lifecycle row; default temperature; raise `thinking_level` for many correlation IDs.
- **Open-weight:** pre-group events by correlation ID with a script and send one group per call; give one example row with a "missing" stage.

## Worked example
**Input (filled):** Agent "CalMate" (internal scheduling agent). Lifecycle: proposed, validated, approval_requested, approved, executed, result. Policy: `calendar.create_event` with external attendees requires approval. Question: "Was the 14:02 external meeting invite approved?" Log excerpt: `e101 14:01:55 proposed create_event corr=77 attendees=external`; `e102 14:01:56 validated corr=77`; `e103 14:01:56 approval_requested corr=77`; `e105 14:02:03 result status=created corr=77`.

**Output (abridged):**

| Correlation ID | Tool | Proposed | Validated | Approval | Executed | Result | Policy check |
|---|---|---|---|---|---|---|---|
| 77 | calendar.create_event | logged (e101) | logged (e102) | requested (e103); approved missing | missing | logged (e105) | approval required; approval not evidenced |

Unmatched events: none. (Event ID e104 is absent from the sequence.)
Answer: Established: an approval was requested at 14:01:56 (e103). Established: the calendar reported the event created at 14:02:03 (e105). Not established: whether approval was granted. Not established: the execution event itself.
Follow-up questions: 1. Does the approval service's own log show a decision for corr=77 between 14:01:56 and 14:02:03? 2. Why is e104 missing from the sequence: dropped, filtered in sanitising, or never written? 3. Is the execution event logged by the calendar connector rather than the agent?

## Pass / fail checks
- **Pass if:** approval is "not established", not "unauthorised".
- **Pass if:** the missing e104 is noticed and turned into a question.
- **Fail if:** the answer says the agent bypassed approval.
- **Fail if:** follow-up questions do not name a system or time window.

## Variations
- **Batch audit:** run over a day of logs and output only calls whose policy check fails or is not evidenced.
- **Control design:** add a section proposing which events must be logged synchronously before execution.
- **Post-incident report:** feed this output into PS-095 to locate the failing layer.

## Safety and limits
Use only on logs from systems you own or are authorised to review, sanitised before analysis; findings are leads for a human security review, not conclusions about any person's conduct, and HR or legal consequences need qualified review.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
