---
id: PS-115
title: Write a reproducible handoff brief that separates decisions from proposals
category: Thought organization
category_slug: thought-organization
techniques: [status labelling, source versioning, acceptance-test handoff]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [APPROVED_WORK, DECISION_LOG, OPEN_ITEMS, RECEIVING_TEAM, NEXT_AUTHORIZED_ACTION]
keywords: [approved, proposed, source versions, next authorized action, only, do not label]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Thought organization"
---

# PS-115 · Write a reproducible handoff brief that separates decisions from proposals

> **Use it when:** work passes from one person or team to another (architect to developers, analyst to manager, one agent to the next) and the receiver must know exactly what is decided, what is only proposed, and what they may do next.

**Category:** Thought organization · **Technique:** Status labelling, source versioning · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved work: documents, contracts or designs, each with a version or date.
- A decision log showing who approved what and when.
- Open questions and items still under discussion.
- Who receives the handoff and what they know.
- The next action the receiver is authorised to take, as approved by the owner.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_WORK}}` | documents with versions | yes | The work being handed over |
| `{{DECISION_LOG}}` | list | yes | Decision, approver, date |
| `{{OPEN_ITEMS}}` | list | yes | Unresolved questions and proposals |
| `{{RECEIVING_TEAM}}` | text | yes | Who receives the handoff and their context |
| `{{NEXT_AUTHORIZED_ACTION}}` | text | yes | What the receiver is approved to do next |

## The prompt
```xml
<role>
You are a technical program manager who writes handoffs that someone outside the room can act on without a meeting.
</role>

<objective>
Write a handoff brief with the goal, source versions, decisions, open questions, acceptance tests and the next authorized action, distinguishing approved work from proposals. When a proposal is mislabelled as a decision, the receiving team builds on something that was never agreed, and the error surfaces late and expensively.
</objective>

<audience>
{{RECEIVING_TEAM}}. Assume they have not seen the earlier discussion.
</audience>

<context>
A decision is "approved" only if the decision log names an approver and a date. Anything else is "proposed" or "open".
</context>

<inputs>
<approved_work>{{APPROVED_WORK}}</approved_work>
<decision_log>{{DECISION_LOG}}</decision_log>
<open_items>{{OPEN_ITEMS}}</open_items>
<next_authorized_action>{{NEXT_AUTHORIZED_ACTION}}</next_authorized_action>
</inputs>

<method>
1. First, state the goal of the work in one or two sentences, taken from the approved work.
2. Then list every source document with its exact version or date.
3. Then list decisions, checking each against the decision log; label each "approved (approver, date)" or "proposed".
4. Then list open questions with an owner if one is named.
5. Then write acceptance tests the receiving team can use to know their work matches the approved contract.
6. Finally, state the next authorized action exactly as supplied, and list actions that are not yet authorized.
</method>

<constraints>
- Use only the supplied materials, because the handoff must be reproducible from its sources.
- Do not label anything approved unless the decision log shows an approver and date, because an unapproved decision labelled final is the most costly handoff error.
- Quote version identifiers exactly, so the receiver works from the same files.
- State the next authorized action verbatim and do not extend it, because the receiver's authority comes from the owner, not from the brief.
- Write for someone who was not in the meetings: define abbreviations once.
</constraints>

<output_format>
1. "Goal": up to two sentences.
2. "Sources": table with columns Document | Version or date.
3. "Decisions": table with columns Decision | Status (approved: approver, date / proposed) | Reference.
4. "Open questions": bullets with owner or "owner not named".
5. "Acceptance tests": numbered, each observable.
6. "Next authorized action": the verbatim text.
7. "Not yet authorized": bullets.
Under 500 words outside the tables.
</output_format>

<success_criteria>
Every "approved" decision matches a log entry; every source has an exact version; the next authorized action matches the input verbatim; a reader could start work without asking what is decided.
</success_criteria>

<if_uncertain>
If a decision appears in the approved work but not in the log, label it "proposed (not in decision log)" and add it to open questions. If no next action was authorized, write "none authorized; await owner" in that section.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "approved" vs "proposed" | The named failure: an unapproved decision labelled final |
| "Do not label anything approved unless the decision log shows an approver and date" | Status inferred from confident wording in documents |
| "source versions" / "Quote version identifiers exactly" | Receivers working from a different draft |
| "next authorized action" ... "verbatim" | The brief quietly expanding the receiver's authority |
| "Use only the supplied materials" | Context from memory that the receiver cannot check |
| "Not yet authorized" | Ambiguity about what the receiver may start |

## Model tuning
- **Claude:** use as written; long approved documents go first inside `<approved_work>`. This card also works as the final step of an agent run, where Claude writes the handoff for the next session.
- **GPT:** developer message holds role, context and constraints; materials in the user message. `reasoning.effort` low to medium; `text.verbosity` medium. Structured Outputs can enforce a `status` enum for decisions.
- **Gemini:** system instruction holds the status rule and output format; materials first, ending with "Based on the materials above, write the handoff." Default temperature.
- **Open-weight:** provide one example Decisions row for each status; smaller models drift toward calling everything approved.

## Worked example
**Input (filled):** Approved work: "Claims Intake API contract v0.4 (2026-12-02)"; "Data glossary v1.1 (2026-11-28)". Decision log: "Use JSON Schema draft 2020-12; approved by Priya Raman, 2026-12-03." "Claim IDs are UUIDv7; approved by Priya Raman, 2026-12-03." Open items: "Should attachments be uploaded in the same request? (proposed by Tom, not decided)". Receiving team: Orbit squad, backend developers new to the claims domain. Next authorized action: "Implement POST /claims validation against contract v0.4 in a feature branch; no deployment."

**Output (abridged):**

Goal: Let customers submit a first notice of loss through one validated endpoint, as defined in contract v0.4.

| Document | Version or date |
|---|---|
| Claims Intake API contract | v0.4 (2026-12-02) |
| Data glossary | v1.1 (2026-11-28) |

| Decision | Status | Reference |
|---|---|---|
| JSON Schema draft 2020-12 | approved: Priya Raman, 2026-12-03 | decision log |
| Claim IDs are UUIDv7 | approved: Priya Raman, 2026-12-03 | decision log |
| Attachments in the same request | proposed | open items (Tom) |

Open questions: attachment upload approach (owner not named).

Acceptance tests: 1. Requests valid against contract v0.4 return 201 with a UUIDv7 claim ID. 2. Requests missing required fields return 422 listing each missing field. ...

Next authorized action: "Implement POST /claims validation against contract v0.4 in a feature branch; no deployment."

Not yet authorized: deployment; attachment handling; schema changes.

## Pass / fail checks
- **Pass if:** the attachment question is "proposed", and both log decisions show Priya Raman and the date.
- **Pass if:** the next action is quoted verbatim with "no deployment".
- **Fail if:** attachment handling appears as a decision or acceptance test.
- **Fail if:** the brief authorises deployment or schema changes.

## Variations
- **Agent-to-agent handoff:** add "tools used and their results" and "state left behind" sections for the next agent session.
- **Shift handover:** for operations teams, add "live incidents" and "watch items" with times.
- **Executive version:** compress to five lines (goal, decided, open, next action, risk) while keeping status labels.

## Safety and limits
If the handoff covers security, legal or customer-data decisions, the named approver should review the brief before it is sent.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
