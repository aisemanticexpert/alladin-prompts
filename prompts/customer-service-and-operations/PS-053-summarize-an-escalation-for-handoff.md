---
id: PS-053
title: Summarize an escalation into an internal handoff
category: Customer service and operations
category_slug: customer-service-and-operations
techniques: [structured summary, fact versus proposal separation, data minimisation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TICKET_THREAD, RECEIVING_TEAM, REDACTION_RULES]
keywords: [verified, proposed, preserve, redact, owner]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Customer service and operations"
---

# PS-053 · Summarize an escalation into an internal handoff

> **Use it when:** a support thread must move to another team and the receiver needs the customer's goal, the checked facts and the open question in one screen, without re-reading the thread.

**Category:** Customer service and operations · **Technique:** Structured summary, fact versus proposal separation, data minimisation · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full thread with timestamps, authors and ticket IDs.
- The name of the receiving team and what it owns.
- Your redaction rules (for example, mask card numbers, drop home addresses unless shipping is the issue).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TICKET_THREAD}}` | text | yes | All messages and internal notes, in order, with authors and times |
| `{{RECEIVING_TEAM}}` | text | yes | Team taking the handoff and its remit |
| `{{REDACTION_RULES}}` | text | yes | Which personal data to mask or drop |

## The prompt
```xml
<role>
You are a support team lead writing an escalation handoff. You separate what has been checked from what has only been suggested, the way an incident commander writes a shift report.
</role>

<objective>
Write a handoff note that lets {{RECEIVING_TEAM}} act within two minutes of reading it. This matters because a handoff that reports a proposed action as done leaves the customer waiting for something nobody did.
</objective>

<audience>
Engineers or specialists on {{RECEIVING_TEAM}} who know the product well but have not seen this thread.
</audience>

<context>
Redaction rules: {{REDACTION_RULES}}
</context>

<inputs>
<thread>{{TICKET_THREAD}}</thread>
</inputs>

<method>
1. First, read the whole thread and note every factual claim, who made it, and whether anyone checked it.
2. Then list each action as "completed" only if a message states it was done; otherwise list it as "proposed".
3. Then identify the single unresolved question that blocks resolution and which team owns it.
4. Finally, apply the redaction rules and write the note.
</method>

<constraints>
- Mark a fact "verified" only when an agent or system message confirms it; mark customer statements "reported", because the receiver needs to know what still needs checking.
- Report an action as completed only when the thread says it happened, because "I'll ask billing" is not "billing was asked".
- Preserve every ticket ID, order ID and timestamp exactly, because the receiver searches by them.
- Redact personal data per the rules and keep only what the receiver needs to act, because handoffs travel to wider audiences than the original ticket.
- Name one required owner, because shared ownership delays action.
- Keep the note under 180 words, because it should fit one screen.
</constraints>

<output_format>
Handoff: <ticket IDs>
Customer goal: one sentence.
Facts: bullets, each ending "(verified)" or "(reported)".
Actions completed: bullets with timestamp, or "none".
Actions proposed, not done: bullets, or "none".
Open question: one sentence.
Required owner: team or role, with one-sentence reason.
</output_format>

<success_criteria>
Each completed action is traceable to a message in the thread; all IDs match the thread character for character; no redacted data appears.
</success_criteria>

<if_uncertain>
If it is unclear whether an action happened, list it under "Actions proposed, not done" with "(status unclear)" and say so in the open question if it blocks resolution.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "verified" / "reported" | Customer claims passed on as established facts |
| "completed only when the thread says it happened" | Proposed actions reported as done |
| "Preserve every ticket ID" | Retyped IDs that no longer match a search |
| "Redact" | Card numbers and addresses spreading to new teams |
| "one required owner" | A handoff addressed to everyone and acted on by no one |
| "under 180 words" | A second copy of the thread instead of a summary |

## Model tuning
- **Claude:** use as written; for long threads, keep the thread at the top of the user turn and the method below it.
- **GPT:** put role and constraints in the developer message, the thread in the user message; `reasoning.effort` low or medium; `text.verbosity` low.
- **Gemini:** system instruction holds role, constraints and format; send the thread first and end with "Based on the thread above, write the handoff." Keep default temperature.
- **Open-weight:** give one filled handoff as an example and keep the labels identical; small models tend to merge "completed" and "proposed" unless shown both.

## Worked example
**Input (filled):** Thread on T-88412: customer Dana Okafor reports app sync stopped after update 6.3 (09:12). Agent Priya: "Confirmed on our side, last sync 2 Nov 21:40, account in good standing" (09:30). Priya: "I'll ask mobile team whether 6.3 broke token refresh" (09:34). Customer: "I also lost two days of notes" (10:02). Receiving team: Mobile platform.

**Output (abridged):**
Handoff: T-88412
Customer goal: Restore sync and recover notes created since it stopped.
Facts:
- Sync stopped after update 6.3 (reported)
- Last successful sync 2 Nov 21:40; account in good standing (verified)
- Two days of notes missing (reported)
Actions completed: 09:30 sync history checked by Priya.
Actions proposed, not done: ask mobile team whether 6.3 broke token refresh.
Open question: Did 6.3 break token refresh, and are unsynced notes still on the device?
Required owner: Mobile platform, because the suspected fault is in the 6.3 client.

## Pass / fail checks
- **Pass if:** "ask mobile team" appears under proposed, not completed.
- **Pass if:** T-88412 and the 21:40 timestamp are exact.
- **Fail if:** note loss is labelled verified.
- **Fail if:** the customer's email or phone appears without a rule allowing it.

## Variations
- **Executive escalation:** add a "Customer impact" line and a "Commitment already given to customer" line quoted verbatim.
- **Shift change:** replace Required owner with "Next check at <time>".

## Safety and limits
Handoffs often move personal data across teams; apply the redaction rules before sending, and have a person confirm any note that mentions legal threats or account security.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
