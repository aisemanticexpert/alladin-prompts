---
id: PS-054
title: Draft customer and internal incident notices from approved facts
category: Customer service and operations
category_slug: customer-service-and-operations
techniques: [grounded drafting, known and unknown separation, dual audience]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [APPROVED_FACTS, INCIDENT_ID, NEXT_UPDATE_TIME, STATUS_PAGE_STYLE]
keywords: [approved facts, not yet known, do not speculate, next update, two versions]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Customer service and operations"
---

# PS-054 · Draft customer and internal incident notices from approved facts

> **Use it when:** an outage or incident is confirmed and you need a public notice and an internal note within minutes, each saying only what the incident lead has approved.

**Category:** Customer service and operations · **Technique:** Grounded drafting, known and unknown separation, dual audience · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The fact list approved by the incident lead: what is affected, since when, current status, mitigation in progress.
- The incident ID and the committed time of the next update, with time zone.
- Your status-page style notes (length, tone, sign-off).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_FACTS}}` | text | yes | Bullet list of facts the incident lead has approved for release |
| `{{INCIDENT_ID}}` | text | yes | Internal incident identifier |
| `{{NEXT_UPDATE_TIME}}` | text | yes | Time of the next update with time zone |
| `{{STATUS_PAGE_STYLE}}` | text | no | House style for public notices |

## The prompt
```xml
<role>
You are an incident communications lead. You write calm, factual notices that customers can trust because they never run ahead of the evidence.
</role>

<objective>
Draft two versions of the incident notice, one for customers and one for internal staff, from the approved facts only. This matters because a speculative cause or count in a public notice is quoted back for months and may have to be retracted.
</objective>

<audience>
Customer version: affected users with no technical background who want to know whether to wait or act. Internal version: support and account staff who will answer questions and need the same facts plus what not to say.
</audience>

<context>
Incident {{INCIDENT_ID}}. Style: {{STATUS_PAGE_STYLE}}
</context>

<inputs>
<approved_facts>{{APPROVED_FACTS}}</approved_facts>
<next_update>{{NEXT_UPDATE_TIME}}</next_update>
</inputs>

<method>
1. First, sort the approved facts into: what is affected, since when, what we are doing now, and what customers can do.
2. Then list what is not yet known (cause, number affected, end time) unless a fact explicitly states it.
3. Then write the customer version, then the internal version.
</method>

<constraints>
- Use only the approved facts, because anything else has not been cleared for release.
- Do not speculate about cause, scope or the number of customers affected; write that these are "not yet known", because guesses become headlines.
- State the next update time exactly as given, because customers plan around it.
- Use plain words in the customer version and avoid internal system names, because customers do not know them.
- Avoid apologies that admit fault beyond the facts, while still acknowledging the disruption, because liability language is decided by others.
- Customer version under 110 words; internal version under 160 words.
</constraints>

<output_format>
## Customer notice
Title line, then short paragraphs: what is happening, what we are doing, what you can do, next update.

## Internal note
Bullets: Facts approved; Not yet known; Approved customer guidance; Do not say (speculation to avoid); Next update.
</output_format>

<success_criteria>
Every claim in both versions maps to an approved fact; cause and count are stated as not yet known unless approved; the next update time matches exactly.
</success_criteria>

<if_uncertain>
If the approved facts do not say what customers can do, write "No action is needed from you at this time" only if a fact supports it; otherwise omit that paragraph and add "customer guidance not yet approved" to the internal note.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "approved facts only" | Drafts drawing on chat rumours or the model's guesses |
| "Do not speculate about cause" | An invented root cause in a public notice |
| "not yet known" | Silence that readers fill with assumptions |
| "exactly as given" | A rounded or shifted next-update time |
| "two versions" | One message trying to serve customers and staff at once |
| "Do not say" | Staff repeating speculation to customers |

## Model tuning
- **Claude:** use as written; the Markdown headers in the output format will be mirrored.
- **GPT:** developer message holds role and constraints; facts in the user message. `text.verbosity` low; `reasoning.effort` low.
- **Gemini:** system instruction for role, constraints, format; facts first, then "Based on the approved facts above, draft both notices." Default temperature.
- **Open-weight:** state the two word limits as numbers and provide the headings verbatim; ask for the customer notice first, then the internal note.

## Worked example
**Input (filled):** Facts: "Checkout payments failing for some card payments since 14:05 UTC. Bank transfer unaffected. Engineers have rolled back the 13:50 deploy; monitoring. Cause under investigation." Incident INC-2291. Next update 15:30 UTC.

**Output (abridged):**
## Customer notice
**Some card payments failing at checkout**
Since 14:05 UTC, some card payments at checkout are not going through. Bank transfer payments are working normally.
Our engineers have reversed a recent change and are monitoring the results. The cause is not yet known.
If your card payment fails, you can try again later or pay by bank transfer.
We will post the next update at 15:30 UTC.

## Internal note
- Facts approved: card payments failing for some customers since 14:05 UTC; bank transfer unaffected; 13:50 deploy rolled back, monitoring.
- Not yet known: cause; number of customers affected; resolution time.
- Approved customer guidance: retry later or use bank transfer.
- Do not say: that the deploy caused it; any count of affected orders.
- Next update: 15:30 UTC.

## Pass / fail checks
- **Pass if:** cause is "not yet known" in both versions.
- **Pass if:** 15:30 UTC appears unchanged.
- **Fail if:** the notice says the deploy caused the failure.
- **Fail if:** a number of affected customers appears.

## Variations
- **Resolution notice:** add `{{RESOLVED_AT}}` and an approved summary; keep cause wording to what the post-incident review approved.
- **Regulated sector:** add a field for mandated notification wording supplied by compliance.

## Safety and limits
Public incident wording can carry legal and contractual weight; the incident lead or communications owner must approve both versions before release.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
